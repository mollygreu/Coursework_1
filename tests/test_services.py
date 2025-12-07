from src.services import search_operations, count_categories, get_large_operations


def test_search_operations():
    ops = [
        {"description": "Оплата услуг"},
        {"description": "Перевод денег"},
        {"description": "Оплата мобильной связи"},
    ]
    result = search_operations(ops, "оплата")
    assert len(result) == 2


def test_count_categories():
    ops = [
        {"description": "Перевод"},
        {"description": "Перевод"},
        {"description": "Оплата"},
    ]
    assert count_categories(ops) == {"Перевод": 2, "Оплата": 1}


def test_large_operations():
    ops = [
        {"operationAmount": {"amount": "100"}},
        {"operationAmount": {"amount": "5000"}},
        {"operationAmount": {"amount": "12000"}},
    ]
    result = get_large_operations(ops, 1000)
    assert len(result) == 2
