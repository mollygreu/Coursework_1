from src.widgets import format_operation


def test_format_operation():
    op = {
        "date": "2024-12-03T10:00:00.000000",
        "description": "Оплата услуг",
        "from": "1234567812345678",
        "to": "40817810099910004312",
        "operationAmount": {
            "amount": "1500",
            "currency": {"name": "RUB"},
        },
    }

    result = format_operation(op)
    assert "Оплата услуг" in result
    assert "1234 56** **** 5678" in result
    assert "**4312" in result
    assert "1500 RUB" in result
