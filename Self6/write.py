n = int(input("Кількість студентів: "))
groups = {"КН-1": [], "КН-2": []}

valid_count = 0

while valid_count < n:
    parts = input("Прізвище Група Оцінка: ").split()
    if len(parts) != 3:
        print("Невірний формат, спробуйте ще раз")
        continue

    surname, group, score_str = parts

    if group not in groups:
        print("Невідома група, пропускаю")
        continue

    try:
        score = int(score_str)
    except ValueError:
        print("Оцінка має бути цілим числом, спробуйте ще раз")
        continue

    groups[group].append((surname, group, score))
    valid_count += 1


def save_group_file(filename, rows, group_name):
    avg = sum(r[2] for r in rows) / len(rows) if rows else 0.0
    avg_text = f"{avg:.1f}"
    label = "Група " + group_name

    w1 = max([len(r[0]) for r in rows] + [len(label)])
    w2 = max([len(r[1]) for r in rows] + [len(group_name)])
    w3 = max([len(str(r[2])) for r in rows] + [len(avg_text)])

    lines = []
    for surname, group, score in rows:
        col1 = surname.ljust(w1)
        col2 = group.ljust(w2)
        col3 = str(score).rjust(w3)
        lines.append(col1 + "  " + col2 + "  " + col3)

    left_total = (label + " " + group_name).ljust(w1 + w2 + 2)
    lines.append(left_total + "  " + avg_text.rjust(w3))

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


for filename, group_name in [("group_1.txt", "КН-1"), ("group_2.txt", "КН-2")]:
    save_group_file(filename, groups[group_name], group_name)
    print(filename + ":")
    with open(filename, encoding="utf-8") as f:
        print(f.read(), end="")
