from src.masks import mask_card, mask_account


def test_mask_card():
    assert mask_card("1234567812345678") == "1234 56** **** 5678"


def test_mask_account():
    assert mask_account("40817810099910004312") == "**4312"
