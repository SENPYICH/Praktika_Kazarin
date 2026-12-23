"""Экспорт результатов анализа в CSV."""

import csv
from pathlib import Path
from typing import Iterable


def export_rows(rows: Iterable[dict[str, str]], destination: Path) -> None:
    """Сохранить строки в CSV с заголовками."""
    rows = list(rows)
    fieldnames = list(rows[0].keys()) if rows else ["name", "value"]
    with destination.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
