"""Формирование отчёта о качестве CSV-данных."""

from collections import Counter


def build_validation_report(rows: list[dict[str, str]]) -> dict[str, object]:
    """Вернуть сводку по пустым значениям и повторяющимся именам."""
    empty_values = sum(
        1 for row in rows
        if not row.get("name", "").strip() or not row.get("value", "").strip()
    )
    name_counts = Counter(row.get("name", "").strip() for row in rows)
    duplicates = sorted(name for name, count in name_counts.items() if name and count > 1)
    return {
        "total_rows": len(rows),
        "rows_with_empty_fields": empty_values,
        "duplicate_names": duplicates,
    }
