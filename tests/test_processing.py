from src.processing import filter_operations, sort_operations_by_date, format_date


def test_filter_operations():
    data = [
        {"state": "EXECUTED"},
        {"state": "CANCELED"},
        {"state": "EXECUTED"},
    ]
    assert len(filter_operations(data)) == 2


def test_sort_operations_by_date():
    data = [
        {"date": "2024-12-01T10:00:00.000000"},
        {"date": "2024-12-03T10:00:00.000000"},
        {"date": "2024-12-02T10:00:00.000000"},
    ]
    sorted_data = sort_operations_by_date(data)
    assert sorted_data[0]["date"] == "2024-12-03T10:00:00.000000"


def test_format_date():
    assert format_date("2024-12-03T10:00:00.000000") == "03.12.2024"
