from src.widgets import mask_card, format_operation


def test_mask_card_16_digits():
    assert mask_card("1234567812345678") == "1234 56** **** 5678"


def test_mask_card_shorter():
    assert mask_card("123456") == "**3456"


def test_mask_card_too_short():
    assert mask_card("123") == "123"


def test_format_operation():
    operation = {
        "date": "2024-12-03T10:00:00.000000",
        "description": "Перевод организации",
        "from": "1234567812345678",
        "to": "8765432187654321",
        "operationAmount": {
            "amount": "1500",
            "currency": {"name": "RUB"}
        }
    }

    result = format_operation(operation)

    expected = (
        "03.12.2024 Перевод организации\n"
        "1234 56** **** 5678 -> 8765 43** **** 4321\n"
        "1500 RUB\n"
    )

    assert result == expected
