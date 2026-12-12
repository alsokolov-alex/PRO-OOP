from collections.abc import Iterator

import pytest

from src.main import Category, Product


@pytest.fixture(autouse=True)
def reset_counters() -> Iterator[None]:
    Category.category_count = 0
    Category.product_count = 0
    yield


@pytest.fixture
def products() -> list[Product]:
    return [
        Product("Samsung Galaxy S23", "256 ГБ, серый", 85000.0, 5),
        Product("iPhone 14", "128 ГБ, синий", 90000.0, 3),
    ]


def test_product_init(products: list[Product]) -> None:
    product = products[0]
    assert product.name == "Samsung Galaxy S23"
    assert product.description == "256 ГБ, серый"
    assert product.price == 85000.0
    assert product.quantity == 5


def test_category_init(products: list[Product]) -> None:
    category = Category("Смартфоны", "Мобильные телефоны", products)
    assert category.name == "Смартфоны"
    assert category.description == "Мобильные телефоны"
    assert category.products == products
    assert isinstance(category.products, list)


def test_counters(products: list[Product]) -> None:
    Category("Смартфоны", "Мобильные телефоны", products)
    assert Category.category_count == 1
    assert Category.product_count == len(products)


def test_counters_accumulate(products: list[Product]) -> None:
    Category("Смартфоны", "Мобильные телефоны", products)
    Category("Ноутбуки", "Портативные компьютеры", [products[0]])
    assert Category.category_count == 2
    assert Category.product_count == 3


def test_price_setter_valid(products: list[Product]) -> None:
    product = products[0]
    product.price = 90000.0
    assert product.price == 90000.0


def test_price_setter_zero(capsys: "pytest.CaptureFixture[str]") -> None:
    product = Product("X", "desc", 100.0, 1)
    product.price = 0
    captured = capsys.readouterr()
    assert product.price == 100.0
    assert "Цена не должна быть нулевая или отрицательная" in captured.out


def test_price_setter_negative(capsys: "pytest.CaptureFixture[str]") -> None:
    product = Product("X", "desc", 100.0, 1)
    product.price = -50
    assert product.price == 100.0


def test_category_empty_products() -> None:
    category = Category("Пусто", "Нет товаров", [])
    assert category.products == []
    assert Category.product_count == 0
