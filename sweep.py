import random
import statistics
from simulation import run_simulation

STEPS = 500
SIGMA = 1
N_RUNS = 50   # raise to 1000 for the final numbers


def run_many(steps, sigma, n_runs):
    results = []
    for spread in range(1, 11):
        final_pnls = []
        trade_counts = []
        max_invs = []
        for run in range(n_runs):
            random.seed(run)  # same price paths for every spread
            _, pnls, inventories, n_trades = run_simulation(steps, spread, sigma)
            final_pnls.append(pnls[-1])
            trade_counts.append(n_trades)
            max_invs.append(max(abs(i) for i in inventories))

        avg_pnl = statistics.mean(final_pnls)
        std_err = statistics.stdev(final_pnls) / len(final_pnls) ** 0.5
        results.append((
            spread,
            avg_pnl,
            std_err,
            statistics.mean(trade_counts),
            statistics.mean(max_invs),
        ))
    return results


if __name__ == "__main__":
    print(f"steps={STEPS} sigma={SIGMA} runs per spread={N_RUNS}\n")
    print("spread   avg PnL   std err   avg trades   avg max|inv|")
    results = run_many(STEPS, SIGMA, N_RUNS)
    for spread, pnl, se, trades, inv in results:
        print(f"{spread:6d}   {pnl:7.1f}   {se:7.1f}   {trades:10.1f}   {inv:12.1f}")

    best = max(results, key=lambda r: r[1])
    print(f"\nBest spread: {best[0]} (avg PnL {best[1]:.1f} +/- {best[2]:.1f})")