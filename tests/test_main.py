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
    # геттер теперь возвращает строку со строковыми представлениями товаров
    assert isinstance(category.products, str)
    assert "Samsung Galaxy S23" in category.products
    assert "iPhone 14" in category.products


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
    assert category.products == ""
    assert Category.product_count == 0


def test_product_str() -> None:
    product = Product("Яблоко", "Красное", 80.0, 15)
    assert str(product) == "Яблоко, 80.0 руб. Остаток: 15 шт."


def test_category_str() -> None:
    product1 = Product("Товар 1", "Описание", 100.0, 10)
    product2 = Product("Товар 2", "Описание", 200.0, 5)
    category = Category("Фрукты", "Описание", [product1, product2])
    assert str(category) == "Фрукты, количество продуктов: 15 шт."


def test_product_add() -> None:
    a = Product("Товар A", "Описание", 100.0, 10)
    b = Product("Товар B", "Описание", 200.0, 2)
    assert a + b == 1400


def test_product_add_invalid_type() -> None:
    a = Product("Товар A", "Описание", 100.0, 10)
    with pytest.raises(TypeError):
        a + "не продукт"


def test_new_product_creates() -> None:
    params = {"name": "Новинка", "description": "desc", "price": 5000.0, "quantity": 3}
    product = Product.new_product(params)
    assert product.name == "Новинка"
    assert product.price == 5000.0
    assert product.quantity == 3


def test_new_product_merges_existing() -> None:
    existing = Product("Товар", "desc", 200.0, 5)
    result = Product.new_product({"name": "Товар", "price": 150.0, "quantity": 3}, [existing])
    assert result is existing
    assert result.quantity == 8
    assert result.price == 200.0  # остаётся более высокая цена