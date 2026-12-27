"""Solana 1H paper bot: 44% cash floor, dip ladder below the slow mean.

Deterministic, standard library only. Keeps roughly half the equity in cash,
buys two tranches when an asset dips below its 72-bar mean while that mean is
still rising, takes half profit on a solid bounce, and exits on a hard stop or
a break below the 24-bar mean. Rebalances at most every six bars.
"""

import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "vendor"))
import makefun_bars

CASH_FLOOR = 0.44
CAP = 0.12
DIP1 = 0.05
DIP2 = 0.07
TAKE = 0.03
STOP = -0.035
BREAK = 0.025
MIN_NOTIONAL = 1_000_000

history = {}
last_action = {}
took_half = set()


def mean(values):
    return sum(values) / len(values) if values else None


def on_batch(state, batch):
    for bar in batch["bars"]:
        history.setdefault(bar["symbol"], []).append(int(bar["c"]))
    if state.warming_up:
        return []
    seq = state.seq
    equity = state.equity
    orders = []
    spendable = state.cash - int(CASH_FLOOR * equity)
    for symbol in sorted(state.symbols):
        closes = history.get(symbol, [])
        if len(closes) < 30:
            continue
        price = closes[-1]
        slow = mean(closes[-72:])
        fast = mean(closes[-24:])
        slow_prev = mean(closes[-78:-6]) if len(closes) >= 78 else slow
        held = state.positions.get(symbol)
        if held and held.qty > 0:
            value = state.value(symbol, held.qty)
            pnl = (value - held.cost) / held.cost if held.cost else 0.0
            if pnl <= STOP or price < fast * (1 - BREAK):
                orders.append({"side": "sell", "symbol": symbol, "qty": held.qty,
                               "max_slippage_bps": 300})
                took_half.discard(symbol)
                last_action[symbol] = seq
                continue
            if pnl >= TAKE and symbol not in took_half:
                orders.append({"side": "sell", "symbol": symbol, "qty": held.qty // 2,
                               "max_slippage_bps": 300})
                took_half.add(symbol)
                last_action[symbol] = seq
                continue
        if seq - last_action.get(symbol, -99) < 6:
            continue
        if spendable <= MIN_NOTIONAL:
            continue
        dip = 1 - price / slow if slow else 0.0
        rising = slow >= slow_prev
        held_value = state.value(symbol, held.qty) if held else 0
        room = int(CAP * equity) - held_value
        if room <= MIN_NOTIONAL:
            continue
        tranche = 0
        if rising and dip >= DIP2:
            tranche = int(0.07 * equity)
        elif rising and dip >= DIP1:
            tranche = int(0.04 * equity)
        elif held_value == 0 and price > fast and dip < 0 and seq % 24 == 0:
            tranche = int(0.02 * equity)
        amount = min(tranche, room, spendable, state.weight_room(symbol))
        if amount > MIN_NOTIONAL:
            orders.append({"side": "buy", "symbol": symbol,
                           "notional_quote_units": amount,
                           "max_slippage_bps": 300})
            spendable -= amount
            last_action[symbol] = seq
    return orders[:16]


if __name__ == "__main__":
    makefun_bars.run(on_batch)
