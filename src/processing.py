from datetime import datetime
from typing import List, Dict


def filter_operations(operations: List[Dict], state: str = "EXECUTED") -> List[Dict]:
    """Фильтрует операции по статусу."""
    return [op for op in operations if op.get("state") == state]


def sort_operations_by_date(operations: List[Dict]) -> List[Dict]:
    """Сортирует операции по дате (от новой к старой)."""
    return sorted(
        operations,
        key=lambda op: datetime.strptime(op["date"], "%Y-%m-%dT%H:%M:%S.%f"),
        reverse=True,
    )


def format_date(date_str: str) -> str:
    """Преобразует ISO-дату в формат DD.MM.YYYY."""
    dt = datetime.strptime(date_str, "%Y-%m-%dT%H:%M:%S.%f")
    return dt.strftime("%d.%m.%Y")
