import { workflow, node, trigger, expr } from '@n8n/workflow-sdk';

const toolInput = trigger({
  type: 'n8n-nodes-base.executeWorkflowTrigger',
  version: 1.3,
  config: {
    name: 'Tool Input',
    parameters: {
      inputSource: 'workflowInputs',
      workflowInputs: {
        values: [
          { name: 'mode', type: 'string' },
          { name: 'network', type: 'string' },
          { name: 'query', type: 'string' },
          { name: 'pool', type: 'string' },
          { name: 'timeframe', type: 'string' },
          { name: 'aggregate', type: 'string' },
          { name: 'limit', type: 'string' },
          { name: 'minTvl', type: 'string' },
          { name: 'symbolContains', type: 'string' },
          { name: 'chains', type: 'string' },
        ],
      },
    },
  },
});

const buildUrl = node({
  type: 'n8n-nodes-base.code',
  version: 2,
  config: {
    name: 'Build Request',
    parameters: {
      mode: 'runOnceForAllItems',
      language: 'javaScript',
      jsCode: `
const i = $input.first().json;
const g = 'https://api.geckoterminal.com/api/v2/';
let url;
if (i.mode === 'top_pools') url = 'https://yields.llama.fi/pools';
else if (i.mode === 'search') url = g + 'search/pools?page=1&query=' + encodeURIComponent(i.query || '') + (i.network ? '&network=' + i.network : '');
else if (i.mode === 'pool_info') url = g + 'networks/' + i.network + '/pools/' + i.pool + '?include=base_token,quote_token';
else url = g + 'networks/' + i.network + '/pools/' + i.pool + '/ohlcv/' + (i.timeframe || 'hour') + '?currency=usd&aggregate=' + (i.aggregate || '1') + '&limit=' + (i.limit || '72');
return [{ json: { ...i, url } }];
`,
    },
  },
});

const fetchData = node({
  type: 'n8n-nodes-base.httpRequest',
  version: 4.5,
  config: {
    name: 'Fetch Market Data',
    parameters: {
      method: 'GET',
      url: expr('{{ $json.url }}'),
      sendHeaders: true,
      specifyHeaders: 'keypair',
      headerParameters: { parameters: [{ name: 'Accept', value: 'application/json;version=20230302' }] },
      options: { timeout: 60000, response: { response: { neverError: true } } },
    },
  },
});

const jsCode = `
const inp = $('Tool Input').first().json;
const body = $input.first().json;
const mode = inp.mode;
const explorers = {
  eth: 'https://etherscan.io/address/', arbitrum: 'https://arbiscan.io/address/', base: 'https://basescan.org/address/',
  bsc: 'https://bscscan.com/address/', solana: 'https://solscan.io/account/', polygon_pos: 'https://polygonscan.com/address/',
  optimism: 'https://optimistic.etherscan.io/address/',
};
const link = (net, addr) => (explorers[net] || '') + addr;

if (mode === 'top_pools') {
  const projects = ['uniswap-v3', 'pancakeswap-amm-v3', 'orca', 'raydium', 'raydium-amm', 'aerodrome-slipstream'];
  const minTvl = Number(inp.minTvl || 5000000);
  const chains = (inp.chains || '').split(',').map(s => s.trim().toLowerCase()).filter(Boolean);
  const sym = (inp.symbolContains || '').toLowerCase();
  const lim = Number(inp.limit || 15);
  const rows = (body.data || []).filter(p => projects.includes(p.project) && p.tvlUsd >= minTvl
    && (!chains.length || chains.includes(String(p.chain).toLowerCase()))
    && (!sym || String(p.symbol).toLowerCase().includes(sym)))
    .map(p => ({
      id: p.pool, chain: p.chain, dex: p.project, pair: p.symbol, feeTier: p.poolMeta, tvlUsd: Math.round(p.tvlUsd),
      feeApr: p.apyBase, rewardApr: p.apyReward, volume1d: p.volumeUsd1d, volume7d: p.volumeUsd7d,
      turnover1d: p.volumeUsd1d && p.tvlUsd ? +(p.volumeUsd1d / p.tvlUsd).toFixed(3) : null,
      il7d: p.il7d, ilRisk: p.ilRisk, stablecoin: p.stablecoin, tokens: p.underlyingTokens,
    }))
    .sort((a, b) => (b.feeApr || 0) - (a.feeApr || 0)).slice(0, lim);
  return [{ json: { mode, source: 'DeFiLlama yields', count: rows.length, pools: rows } }];
}

if (mode === 'search' || mode === 'pool_info') {
  const arr = mode === 'search' ? (body.data || []) : (body.data ? [body.data] : []);
  const pools = arr.slice(0, 10).map(p => {
    const a = p.attributes || {};
    const rel = p.relationships || {};
    const net = (rel.network && rel.network.data && rel.network.data.id) || inp.network;
    const baseId = rel.base_token && rel.base_token.data && rel.base_token.data.id;
    const quoteId = rel.quote_token && rel.quote_token.data && rel.quote_token.data.id;
    const baseAddr = baseId ? baseId.split('_').slice(1).join('_') : null;
    const quoteAddr = quoteId ? quoteId.split('_').slice(1).join('_') : null;
    return {
      network: net, poolAddress: a.address, name: a.name, dex: rel.dex && rel.dex.data && rel.dex.data.id,
      feePct: a.pool_fee_percentage, reserveUsd: a.reserve_in_usd, fdvUsd: a.fdv_usd,
      volumeUsd24h: a.volume_usd && a.volume_usd.h24, priceChange24h: a.price_change_percentage && a.price_change_percentage.h24,
      txns24h: a.transactions && a.transactions.h24, createdAt: a.pool_created_at,
      baseTokenAddress: baseAddr, quoteTokenAddress: quoteAddr,
      poolContractLink: link(net, a.address), baseTokenLink: baseAddr ? link(net, baseAddr) : null,
      quoteTokenLink: quoteAddr ? link(net, quoteAddr) : null,
      geckoTerminalLink: 'https://www.geckoterminal.com/' + net + '/pools/' + a.address,
    };
  });
  return [{ json: { mode, source: 'GeckoTerminal', pools } }];
}

// ohlcv
const list = (((body.data || {}).attributes || {}).ohlcv_list || []).slice().reverse();
if (!list.length) return [{ json: { mode, error: 'No candles returned', raw: body } }];
const candles = list.map(c => ({ t: c[0] * 1000, o: c[1], h: c[2], l: c[3], c: c[4], v: c[5] }));
const closes = candles.map(c => c.c);
const rets = closes.slice(1).map((c, i) => Math.log(c / closes[i]));
const mean = rets.reduce((a, b) => a + b, 0) / (rets.length || 1);
const sd = Math.sqrt(rets.reduce((a, b) => a + (b - mean) ** 2, 0) / (rets.length || 1));
const trs = candles.slice(1).map((c, i) => Math.max(c.h - c.l, Math.abs(c.h - closes[i]), Math.abs(c.l - closes[i])));
const atr = trs.reduce((a, b) => a + b, 0) / (trs.length || 1);
const last = closes[closes.length - 1];
const hi = Math.max(...candles.map(c => c.h));
const lo = Math.min(...candles.map(c => c.l));
const cfg = {
  type: 'candlestick',
  data: { datasets: [{ label: (inp.pool || '').slice(0, 10) + ' ' + (inp.timeframe || 'hour') + ' candles', data: candles.map(c => ({ x: c.t, o: c.o, h: c.h, l: c.l, c: c.c })) }] },
  options: { scales: { x: { type: 'time' } } },
};
const chartUrl = 'https://quickchart.io/chart?v=3&w=900&h=500&bkg=white&c=' + encodeURIComponent(JSON.stringify(cfg));
return [{ json: {
  mode, network: inp.network, pool: inp.pool, timeframe: inp.timeframe || 'hour', aggregate: inp.aggregate || '1',
  candleCount: candles.length, lastPrice: last, periodHigh: hi, periodLow: lo,
  logReturnStdev: sd, atr, atrPctOfPrice: +(atr / last * 100).toFixed(3),
  rangeHint: { tightLow: last - 1.5 * atr, tightHigh: last + 1.5 * atr, wideLow: last - 4 * atr, wideHigh: last + 4 * atr },
  candlestickChartUrl: chartUrl, recentCandles: candles.slice(-12),
} }];
`;

const format = node({
  type: 'n8n-nodes-base.code',
  version: 2,
  config: { name: 'Shape Result', parameters: { mode: 'runOnceForAllItems', language: 'javaScript', jsCode } },
});

export default workflow('lp-market-data', 'LP Market Data Tool')
  .add(toolInput)
  .to(buildUrl)
  .to(fetchData)
  .to(format);
