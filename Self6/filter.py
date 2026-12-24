excellent = []
good = []

for filename in ("group_1.txt", "group_2.txt"):
    with open(filename, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("Група "):
                continue

            parts = line.split()
            surname = parts[0]
            score = int(parts[-1])
            group = parts[1] if len(parts) >= 3 else ""

            row = (surname, group, score)
            if score > 90:
                excellent.append(row)
            else:
                good.append(row)


def save_category_file(filename, rows):
    summary = "Кількість: " + str(len(rows))
    w1 = max([len(r[0]) for r in rows] + [len(summary)])
    w2 = max([len(r[1]) for r in rows] + [1])
    w3 = max([len(str(r[2])) for r in rows] + [1])

    lines = []
    for surname, group, score in rows:
        col1 = surname.ljust(w1)
        col2 = group.ljust(w2)
        col3 = str(score).rjust(w3)
        lines.append(col1 + "  " + col2 + "  " + col3)

    lines.append(summary)

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")


for filename, rows in [("excellent.txt", excellent), ("good.txt", good)]:
    save_category_file(filename, rows)
    print(filename + ":")
    with open(filename, encoding="utf-8") as f:
        print(f.read(), end="")
