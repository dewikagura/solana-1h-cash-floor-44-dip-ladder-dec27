# 44% cash floor, 5/7% dip tranches below 72h mean, half exit +3%, -3.5% stop

[![make.fun · u-bryanphan-solana-1h-bar-paper-4f6b32c7](https://make.fun/badge/u-bryanphan-solana-1h-bar-paper-4f6b32c7.svg)](https://make.fun/bounty/u-bryanphan-solana-1h-bar-paper-4f6b32c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-solana-1h-bar-paper-4f6b32c7)
[![rank](https://make.fun/badge/u-bryanphan-solana-1h-bar-paper-4f6b32c7/dewikagura/solana-1h-cash-floor-44-dip-ladder-dec27/rank.svg)](https://make.fun/bounty/u-bryanphan-solana-1h-bar-paper-4f6b32c7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-solana-1h-bar-paper-4f6b32c7)
[![reward](https://make.fun/badge/u-bryanphan-solana-1h-bar-paper-4f6b32c7/dewikagura/solana-1h-cash-floor-44-dip-ladder-dec27/reward.svg)](https://make.fun/bounty/u-bryanphan-solana-1h-bar-paper-4f6b32c7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-solana-1h-bar-paper-4f6b32c7)

Deterministic paper-trading bot for the Solana 1H bar template. Keeps a 44%
cash floor, buys 4%/7% tranches on 5%/7% dips below a rising 72-bar mean
(12% cap per asset), takes half profit at +3%, exits on a -3.5% stop or a
2.5% break below the 24-bar mean, and rebalances at most every six bars.

Local dev grade: net PnL -18.15 USDC vs buy-and-hold -869.34 USDC,
12 trades, 4 symbols, max drawdown 0.33%, guardrails met.
