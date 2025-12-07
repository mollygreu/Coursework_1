import re
from typing import List, Dict


def search_operations(operations: List[Dict], pattern: str) -> List[Dict]:
    """Ищет операции по ключевому слову с помощью регулярного выражения."""
    regex = re.compile(pattern, re.IGNORECASE)
    return list(filter(lambda op: regex.search(op.get("description", "")), operations))


def count_categories(operations: List[Dict]) -> Dict[str, int]:
    """Подсчитывает количество операций по категориям."""
    categories = map(lambda op: op.get("description", ""), operations)
    result = {}
    for cat in categories:
        if cat:
            result[cat] = result.get(cat, 0) + 1
    return result


def get_large_operations(operations: List[Dict], amount_limit: float) -> List[Dict]:
    """Возвращает операции, где сумма больше указанного лимита."""
    return list(
        filter(
            lambda op: float(op["operationAmount"]["amount"]) > amount_limit,
            operations,
        )
    )
