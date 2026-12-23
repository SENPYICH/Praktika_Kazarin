"""Простое приложение для анализа CSV-файла."""

import csv
import sys
from pathlib import Path


REQUIRED_COLUMNS = {"name", "value"}


def load_rows(path: Path) -> list[dict[str, str]]:
    """Загрузить строки CSV и проверить структуру файла."""
    with path.open("r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        columns = set(reader.fieldnames or [])
        missing = REQUIRED_COLUMNS - columns
        if missing:
            raise ValueError(
                "В CSV отсутствуют обязательные столбцы: "
                + ", ".join(sorted(missing))
            )
        return list(reader)


def print_summary(rows: list[dict[str, str]]) -> None:
    """Вывести краткую сводку по данным."""
    print(f"Количество записей: {len(rows)}")
    for row in rows:
        print(f"- {row['name']}: {row['value']}")


def main() -> int:
    if len(sys.argv) != 2:
        print("Использование: python src/main.py <путь-к-csv>")
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"Файл не найден: {path}")
        return 2

    try:
        rows = load_rows(path)
    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print(f"Ошибка чтения данных: {error}")
        return 1

    print_summary(rows)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
