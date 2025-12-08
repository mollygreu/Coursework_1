def mask_card(card: str) -> str:
    """
    Маскирует номер карты:
    - если 16 цифр: XXXX XX** **** XXXX
    - если другая длина: оставляет только последние 4 цифры, остальные заменяет **
    """
    if len(card) == 16:
        return f"{card[:4]} {card[4:6]}** **** {card[-4:]}"
    elif len(card) > 4:
        return f"**{card[-4:]}"
    return card


def format_operation(operation: dict) -> str:
    """
    Форматирует операцию для вывода:
    дата, описание, карты (маскированные), сумма и валюта.
    """
    # Дата в формате ДД.ММ.ГГГГ
    date = operation.get("date", "")[:10].split("-")
    if len(date) == 3:
        date = f"{date[2]}.{date[1]}.{date[0]}"
    else:
        date = operation.get("date", "")

    description = operation.get("description", "")
    from_card = mask_card(operation.get("from", "")) if operation.get("from") else ""
    to_card = mask_card(operation.get("to", "")) if operation.get("to") else ""
    amount = operation.get("operationAmount", {}).get("amount", "")
    currency = operation.get("operationAmount", {}).get("currency", {}).get("name", "")

    return f"{date} {description}\n{from_card} -> {to_card}\n{amount} {currency}\n"
