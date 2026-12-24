import matplotlib.pyplot as plt

import numpy as np

plt.style.use("seaborn-v0_8-whitegrid")
fig = plt.figure(figsize=(16, 14))
fig.suptitle(
    "Завдання 4.1: Основні типи діаграм у Matplotlib", fontsize=16, fontweight="bold"
)

semesters = np.arange(1, 7)
gpa = np.array([78, 82, 85, 84, 90, 93])
plt.subplot(3, 3, 1)
plt.plot(semesters, gpa, marker="o", linestyle="-", color="tab:blue", linewidth=2)
plt.title("1. Line plot (Успішність)")
plt.xlabel("Семестр")
plt.ylabel("Бал")
plt.xticks(semesters)

rng = np.random.default_rng(42)
study_hours = rng.uniform(2, 25, 35)
exam_scores = 45 + 2.1 * study_hours + rng.normal(0, 6, 35)
plt.subplot(3, 3, 2)
plt.scatter(
    study_hours, exam_scores, c=exam_scores, cmap="viridis", alpha=0.8, edgecolors="k"
)
plt.title("2. Scatter plot (Години vs Бал)")
plt.xlabel("Години підготовки")
plt.ylabel("Оцінка")

subjects = ["Мат. аналіз", "Python", "БД", "Англ.", "Фізика"]
grades = [84, 96, 89, 92, 79]
plt.subplot(3, 3, 3)
plt.bar(subjects, grades, color=["#4e79a7", "#59a14f", "#f28e2b", "#e15759", "#76b7b2"])
plt.title("3. Bar chart (Оцінки)")
plt.ylabel("Бали")
plt.tick_params(axis="x", rotation=20)

group_scores = rng.normal(82, 9, 120).clip(50, 100)
plt.subplot(3, 3, 4)
plt.hist(group_scores, bins=10, color="steelblue", edgecolor="black", alpha=0.85)
plt.title("4. Histogram (Розподіл балів)")
plt.xlabel("Бал")
plt.ylabel("Кількість студентів")

labels = ["Відмінно", "Добре", "Задовільно", "Незадовільно"]
sizes = [25, 45, 22, 8]
explode = (0.08, 0, 0, 0)
plt.subplot(3, 3, 5)
plt.pie(sizes, labels=labels, explode=explode, autopct="%1.1f%%", startangle=140)
plt.title("5. Pie chart (Частки оцінок)")


deviations = np.array(grades) - 85
plt.subplot(3, 3, 6)
markerline, stemlines, baseline = plt.stem(range(len(subjects)), deviations)
plt.axhline(0, color="black", linewidth=0.8)
plt.xticks(range(len(subjects)), subjects, rotation=20)
plt.title("6. Stem plot (Відхилення від 85)")
plt.ylabel("Різниця")

x_grid = np.linspace(-3, 3, 100)
y_grid = np.linspace(-3, 3, 100)
X, Y = np.meshgrid(x_grid, y_grid)
Z = np.sin(np.sqrt(X**2 + Y**2))
plt.subplot(3, 3, 7)
cp = plt.contourf(X, Y, Z, levels=15, cmap="coolwarm")
plt.colorbar(cp, shrink=0.85)
plt.title("7. Contour plot")
plt.xlabel("x")
plt.ylabel("y")

xq, yq = np.meshgrid(np.linspace(-2, 2, 11), np.linspace(-2, 2, 11))
u = -yq
v = xq
plt.subplot(3, 3, 8)
plt.quiver(xq, yq, u, v, color="darkgreen")
plt.title("8. Quiver (Поле градієнтів)")
plt.xlabel("x")
plt.ylabel("y")


t = np.linspace(0, 1, 500)
signal = np.sin(2 * np.pi * 50 * t) + np.sin(2 * np.pi * 120 * t)
plt.subplot(3, 3, 9)
plt.specgram(signal, Fs=500)
plt.title("9. Spectrogram")
plt.xlabel("Час, с")
plt.ylabel("Частота, Гц")

plt.tight_layout(rect=(0, 0, 1, 0.96))
plt.savefig("task_4_1.png")
