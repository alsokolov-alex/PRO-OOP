import pytest


@pytest.fixture
def sample_transactions() -> list[dict]:
    return [
        {
            "id": 650703,
            "state": "EXECUTED",
            "date": "2023-10-14T16:07:27.778531",
            "amount": "16210.0",
            "currency_name": "Sol.",
            "description": "Перевод организации",
            "from": "Счет 58803643420909336287",
            "to": "Счет 39782749377041093894",
        },
        {
            "id": 359721,
            "state": "EXECUTED",
            "date": "2023-10-14T16:07:27.778531",
            "amount": "16210.0",
            "currency_name": "Sol.",
            "description": "Перевод с карты на карту",
            "from": "Maestro 1596837868705199",
            "to": "Счет 64686463679884754358",
        },
    ]


@pytest.fixture
def sample_csv_content() -> str:
    return (
        "id;state;date;amount;currency_name;description;from;to\n"
        "650703;EXECUTED;2023-10-14T16:07:27.778531;16210.0;Sol.;Перевод организации;"
        "Счет 58803643420909336287;Счет 39782749377041093894\n"
        "359721;EXECUTED;2023-10-14T16:07:27.778531;16210.0;Sol.;Перевод с карты на карту;"
        "Maestro 1596837868705199;Счет 64686463679884754358\n"
    )
