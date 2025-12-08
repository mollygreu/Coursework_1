from src.processing import filter_operations, sort_operations_by_date
from src.widgets import format_operation
import json


def load_data(path: str) -> list:
    """Загружает операции из файла JSON."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Файл не найден.")
        return []
    except json.JSONDecodeError:
        print("Ошибка чтения файла JSON.")
        return []


def main():
    """Главная функция приложения."""
    operations = load_data("data/operations.json")

    executed_ops = filter_operations(operations)
    sorted_ops = sort_operations_by_date(executed_ops)

    for op in sorted_ops[:5]:  # выводим 5 операций
        print(format_operation(op))


if __name__ == "__main__":
    main()
