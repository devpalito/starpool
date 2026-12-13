import { workflow, node, trigger } from '@n8n/workflow-sdk';

// Read-only: reads Uniswap v3 positions for a public address via public RPC (eth, arbitrum, base).
// The wallet address is public; no keys are used or stored.

const toolInput = trigger({
  type: 'n8n-nodes-base.executeWorkflowTrigger',
  version: 1.3,
  config: {
    name: 'Tool Input',
    parameters: {
      inputSource: 'workflowInputs',
      workflowInputs: {
        values: [
          { name: 'address', type: 'string' },
          { name: 'networks', type: 'string' },
        ],
      },
    },
  },
});

// The Code node reads: NonfungiblePositionManager.balanceOf / tokenOfOwnerByIndex / positions,
// Factory.getPool, Pool.slot0, token symbol/decimals; computes price ranges and in-range status.
// Full source is deployed in n8n as workflow V0fDvD10Np9Cpque (LP Wallet Positions Tool).

const readPositions = node({
  type: 'n8n-nodes-base.code',
  version: 2,
  config: { name: 'Read Wallet Positions', parameters: { mode: 'runOnceForAllItems', language: 'javaScript', jsCode: '/* see n8n workflow V0fDvD10Np9Cpque */' } },
});

export default workflow('lp-wallet-positions', 'LP Wallet Positions Tool')
  .add(toolInput)
  .to(readPositions);
