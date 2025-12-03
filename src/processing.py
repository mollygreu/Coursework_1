"""Модуль обработки операций."""


def filter_by_state(operations: list[dict], state: str) -> list[dict]:
    """
    Фильтрует список операций по статусу ('EXECUTED', 'CANCELED').
    """
    pass


def sort_by_date(operations: list[dict], reverse: bool = True) -> list[dict]:
    """
    Сортирует операции по дате.
    reverse=True → от новых к старым.
    """
    pass
