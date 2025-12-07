def mask_card(card_number: str) -> str:
    """Маскирует номер карты: первые 6 и последние 4 остаются, остальное заменяется звёздочками."""
    if len(card_number) < 12:
        return card_number
    return f"{card_number[:4]} {card_number[4:6]}** **** {card_number[-4:]}"


def mask_account(account_number: str) -> str:
    """Маскирует номер счёта, оставляя только последние 4 цифры."""
    return f"**{account_number[-4:]}"
