import matplotlib.pyplot as plt
from simulation import run_simulation


steps = int(input("Enter steps: "))
spread = int(input("Enter spread: "))
sigma = int(input("Enter sigma: "))

true_values, pnls, inventories, trades = run_simulation(steps, spread, sigma)
print(true_values[-1], pnls[-1], inventories[-1], trades)

fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
axes[0].plot(true_values)
axes[0].set_title("True value")
axes[1].plot(pnls)
axes[1].set_title("PnL's")
axes[2].plot(inventories)
axes[2].set_title("Inventories")
# axes[1]: pnls, title "PnL"
# axes[2]: inventories, title "Inventory"
plt.tight_layout()
plt.show()

