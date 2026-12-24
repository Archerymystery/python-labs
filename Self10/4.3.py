import matplotlib.pyplot as plt
import numpy as np

title = (
    input("Введіть заголовок графіка [Користувацький графік]: ").strip()
    or "Користувацький графік"
)
color = (
    input("Введіть колір лінії (напр. blue, red, green, #1f77b4) [blue]: ").strip()
    or "blue"
)
linestyle = input("Введіть стиль лінії (-, --, -., :) [--]: ").strip() or "--"
linewidth_raw = input("Введіть товщину лінії [2.5]: ").strip()
linewidth = float(linewidth_raw) if linewidth_raw else 2.5
show_grid = input("Показувати сітку? (y/n) [y]: ").strip().lower() != "n"
filename = (
    input("Ім'я файлу для збереження [custom_plot.png]: ").strip() or "custom_plot.png"
)

x = np.linspace(0, 10, 200)
y = np.sin(x) * np.exp(-0.1 * x)

fig, ax = plt.subplots(figsize=(8, 5))
ax.plot(
    x,
    y,
    color=color,
    linestyle=linestyle,
    linewidth=linewidth,
    label="y = sin(x) * exp(-0.1x)",
)
ax.set_title(title)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend()
ax.grid(show_grid)

plt.tight_layout()
plt.savefig(filename, dpi=200)
print(f"Графік збережено у файл: {filename}")
