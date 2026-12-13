# StarPool on-chain verification

Generated: 2026-12-13T12:38:47+00:00  
Factories: Ethereum `0x1F98431c8aD98523631AE4a59f267346ea31F984`, Base `0x33128a8fC17869897dcE68Ed026d694621f6FDfD`

**19 verified, 0 mismatch, 0 unverified of 19 pools.**

| Pool | Fee | Chain | Address | Factory getPool | token0/token1/fee match | Status |
|------|-----|-------|---------|-----------------|--------------------------|--------|
| USDC / USDT | 0.01% | Ethereum | `0x3416cf6c708da44db2624d63ea0aaef7113527c6` | `0x3416cf6c708da44db2624d63ea0aaef7113527c6` | yes | **VERIFIED** |
| tBTC / WBTC | 0.01% | Ethereum | `0x73a38006d23517a1d383c88929b2014f8835b38b` | `0x73a38006d23517a1d383c88929b2014f8835b38b` | yes | **VERIFIED** |
| ADI / USDC | 0.05% | Ethereum | `0x41a561b972039a9ccb975a4c17b84c9f95099e15` | `0x41a561b972039a9ccb975a4c17b84c9f95099e15` | yes | **VERIFIED** |
| LINK / WETH | 0.3% | Ethereum | `0xa6cc3c2531fdaa6ae1a3ca84c2855806728693e8` | `0xa6cc3c2531fdaa6ae1a3ca84c2855806728693e8` | yes | **VERIFIED** |
| WETH / USDC | 0.05% | Ethereum | `0x88e6a0c2ddd26feeb64f039a2c41296fcb3f5640` | `0x88e6a0c2ddd26feeb64f039a2c41296fcb3f5640` | yes | **VERIFIED** |
| WETH / USDC | 0.01% | Ethereum | `0xe0554a476a092703abdb3ef35c80e0d76d32939f` | `0xe0554a476a092703abdb3ef35c80e0d76d32939f` | yes | **VERIFIED** |
| WBTC / USDC | 0.3% | Ethereum | `0x99ac8ca7087fa4a2a1fb6357269965a2014abc35` | `0x99ac8ca7087fa4a2a1fb6357269965a2014abc35` | yes | **VERIFIED** |
| WBTC / USDT | 0.3% | Ethereum | `0x9db9e0e53058c89e5b94e29621a205198648425b` | `0x9db9e0e53058c89e5b94e29621a205198648425b` | yes | **VERIFIED** |
| WETH / USDT | 0.3% | Ethereum | `0x4e68ccd3e89f51c3074ca5072bbac773960dfa36` | `0x4e68ccd3e89f51c3074ca5072bbac773960dfa36` | yes | **VERIFIED** |
| AAVE / WETH | 0.3% | Ethereum | `0x5ab53ee1d50eef2c1dd3d5402789cd27bb52c1bb` | `0x5ab53ee1d50eef2c1dd3d5402789cd27bb52c1bb` | yes | **VERIFIED** |
| cbBTC / WETH | 0.3% | Base | `0x8c7080564b5a792a33ef2fd473fba6364d5495e5` | `0x8c7080564b5a792a33ef2fd473fba6364d5495e5` | yes | **VERIFIED** |
| WBTC / WETH | 0.05% | Ethereum | `0x4585fe77225b41b697c938b018e2ac67ac5a20c0` | `0x4585fe77225b41b697c938b018e2ac67ac5a20c0` | yes | **VERIFIED** |
| UNI / WETH | 0.3% | Ethereum | `0x1d42064fc4beb5f8aaf85f4617ae8b3b5b8bd801` | `0x1d42064fc4beb5f8aaf85f4617ae8b3b5b8bd801` | yes | **VERIFIED** |
| cbBTC / USDC | 0.05% | Base | `0xfbb6eed8e7aa03b138556eedaf5d271a5e1e43ef` | `0xfbb6eed8e7aa03b138556eedaf5d271a5e1e43ef` | yes | **VERIFIED** |
| WETH / USDC | 0.3% | Ethereum | `0x8ad599c3a0ff1de082011efddc58f1908eb6e6d8` | `0x8ad599c3a0ff1de082011efddc58f1908eb6e6d8` | yes | **VERIFIED** |
| MNT / USDe | 0.3% | Ethereum | `0x9aac67deef711d438ad711ae495b8cb43a6ee1a8` | `0x9aac67deef711d438ad711ae495b8cb43a6ee1a8` | yes | **VERIFIED** |
| NVDAc / USDC | 0.3% | Base | `0x60661b315553eb81872deea9a66d567cf0ccd33b` | `0x60661b315553eb81872deea9a66d567cf0ccd33b` | yes | **VERIFIED** |
| ANTc / USDC | 1% | Base | `0x04ecf751338812f20a9412ce51d40321ace7e7a1` | `0x04ecf751338812f20a9412ce51d40321ace7e7a1` | yes | **VERIFIED** |
| NVDAc / WETH | 0.3% | Base | `0x8e740d5fa742b763cd82159894b9919ed57e4f70` | `0x8e740d5fa742b763cd82159894b9919ed57e4f70` | yes | **VERIFIED** |

## What this proves

`getPool` returns the canonical pool for the token pair and fee tier on the official factory. The pool contract is then queried directly: `token0()`, `token1()`, `fee()` and `factory()` must all agree with the pair we charted. A different factory answer means the address is not the real pool - the classic fake-pool signature.
