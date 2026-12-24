class File:
    def __init__(self, name: str, size: float) -> None:
        self.set_name(name)
        self.set_size(size)  # у МБ

    def get_name(self) -> str:
        return self._name

    def set_name(self, name: str) -> None:
        if not name.strip():
            raise ValueError("Ім'я файлу не може бути порожнім.")
        self._name = name.strip()

    def get_size(self) -> float:
        return self._size

    def set_size(self, size: float) -> None:
        if size <= 0.0:
            raise ValueError("Розмір файлу має бути більшим за 0.")
        self._size = float(size)

    def __str__(self) -> str:
        return f"{self._name} ({self._size:.2f} МБ)"


class FlashDrive:
    def __init__(self, name: str, max_size: float) -> None:
        self.name = name
        self.max_size = max_size
        self.files: list[File] = []

    def get_current_size(self) -> float:
        total = 0.0
        for f in self.files:
            total += f.get_size()
        return total

    def get_free_size(self) -> float:
        free = self.max_size - self.get_current_size()
        return free if free > 0.0 else 0.0

    def add_file(self, file: File) -> None:
        for f in self.files:
            if f.get_name() == file.get_name():
                raise FileExistsError(
                    f"Файл з ім'ям '{file.get_name()}' уже існує на флешці."
                )

        if self.get_current_size() + file.get_size() > self.max_size:
            raise ValueError(
                f"Недостатньо місця! Потрібно {file.get_size():.2f} МБ, "
                f"вільно {self.get_free_size():.2f} МБ."
            )

        self.files.append(file)
        print(f"Файл '{file.get_name()}' успішно записано.")

    def remove_file(self, name: str) -> None:
        for i, f in enumerate(self.files):
            if f.get_name() == name:
                del self.files[i]
                print(f"Файл '{name}' видалено.")
                return
        raise FileNotFoundError(f"Файл з ім'ям '{name}' не знайдено.")

    def __str__(self) -> str:
        current_size = self.get_current_size()
        free_size = self.get_free_size()
        info = "\n" + "=" * 45 + "\n"
        info += f"Флешка: {self.name}\n"
        info += (
            f"Обсяг: {current_size:.2f} / {self.max_size:.2f} МБ\n"
            + f"(вільно: {free_size:.2f} МБ)\n"
            + "-" * 45
            + "\n"
        )
        if not self.files:
            info += "Файлів немає.\n"
        else:
            info += "Перелік файлів:\n"
            for idx, f in enumerate(self.files, start=1):
                info += f"  {idx}. {f}\n"
        info += "=" * 45 + "\n"
        return info


def main() -> None:
    drive_name = input("Введіть назву флешки: ").strip() or "Kingston"
    while True:
        try:
            max_size = float(input("Введіть максимальний обсяг (МБ): "))
            if max_size > 0:
                break
            print("Обсяг має бути більшим за 0.")
        except ValueError:
            print("Введіть коректне число.")

    flash = FlashDrive(drive_name, max_size)

    while True:
        print("\nМеню:")
        print("1. Додати файл")
        print("2. Видалити файл")
        print("3. Показати інформацію про всі файли")
        print("0. Завершити роботу")

        choice = input("Оберіть дію: ").strip()

        match choice:
            case "1":
                name = input("Введіть ім'я файлу: ").strip()
                try:
                    size = float(input("Введіть розмір файлу (МБ): "))
                    new_file = File(name, size)
                    flash.add_file(new_file)
                except (ValueError, FileExistsError) as e:
                    print(f"Помилка: {e}")

            case "2":
                name = input("Введіть ім'я файлу для видалення: ").strip()
                try:
                    flash.remove_file(name)
                except FileNotFoundError as e:
                    print(f"Помилка: {e}")

            case "3":
                print(flash)

            case "0":
                print("Роботу завершено.")
                break

            case _:
                print("Невірний пункт меню. Спробуйте ще раз.")


if __name__ == "__main__":
    main()
