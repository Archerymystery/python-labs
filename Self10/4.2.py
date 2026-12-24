import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_excel("NN_data.xls", sheet_name="Sheet1")

plt.figure(figsize=(13, 5.5))
plt.suptitle(
    "Завдання 4.2: Залежність Price від характеристик (NN_data.xls, Sheet1)",
    fontsize=13,
    fontweight="bold",
)
plt.subplot(1, 2, 1)
plt.scatter(
    df["CPU GHz"], df["Price"], color="tab:blue", alpha=0.8, edgecolors="k", s=50
)
plt.title("Price від CPU GHz")
plt.xlabel("CPU GHz")
plt.ylabel("Price")
plt.grid(True, linestyle="--", alpha=0.5)

plt.subplot(1, 2, 2)
plt.scatter(
    df["Video RAM"], df["Price"], color="tab:orange", alpha=0.8, edgecolors="k", s=50
)
plt.title("Price від Video RAM (вкладено: HDD)")
plt.xlabel("Video RAM")
plt.ylabel("Price")
plt.xlim(10, 275)
plt.grid(True, linestyle="--", alpha=0.5)

plt.axes((0.74, 0.22, 0.20, 0.34))
plt.scatter(
    df["HDD"],
    df["Price"],
    color="tab:green",
    s=28,
    alpha=0.85,
    edgecolors="k",
    linewidth=0.5,
)
plt.title("Price від HDD", fontsize=9)
plt.xlabel("HDD", fontsize=8)
plt.ylabel("Price", fontsize=8)
plt.tick_params(labelsize=7)
plt.grid(True, linestyle=":", alpha=0.5)

plt.subplots_adjust(left=0.06, right=0.97, top=0.86, bottom=0.13, wspace=0.22)
plt.savefig("task_4_2.png", dpi=150)
