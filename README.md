# Market Making Simulator

A limit order book and matching engine built from scratch in Python,
plus a simulation of a fixed-spread market maker trading against
uninformed noise flow.

## What it does
- Limit order book with heap-based price-time priority
- Lazy deletion for cancels (cancelled orders stay in the heap as
  ghosts and are skipped when they reach the top)
- Matching engine with partial fills; trades execute at the
  resting order's price
- Simulated market: random-walk true value, noise traders, and a
  market maker that cancels and requotes each step while tracking
  cash, inventory and PnL

## How to run
    market_main.py

Settings are set in `main.py`: steps, spread, sigma.

## Example output
Single run: 1000 steps, spread 4, sigma 1
- Final PnL: +1704.71
- Final inventory: -60
- Trades: 1128
<img width="986" height="790" alt="image" src="https://github.com/user-attachments/assets/87aedfbd-18c8-47ed-89ea-788edebd4c40" />


## Limitations
- Noise flow is uninformed, so there is no adverse selection
- Noise orders rest in the book indefinitely
- Market maker does not manage inventory
- Results come from single runs and are not averaged

## Used extensions
- Averaging over many runs with multiple consecutive steps to find best spread, used an AI tool to create the loop for results, the simulation and engine are mine

## Files
order.py, bookorder.py, agents.py, simulation.py, market_main.py
