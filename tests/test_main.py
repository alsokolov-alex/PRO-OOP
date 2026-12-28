from collections.abc import Iterator
from unittest.mock import patch

import pytest

from src.main import BaseProduct, Category, LawnGrass, Product, Smartphone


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


def test_base_product_cannot_be_instantiated() -> None:
    with pytest.raises(TypeError):
        BaseProduct("Тест", "Описание", 100.0, 1)  # type: ignore[abstract, call-arg]


def test_mixin_prints_creation_info(capsys: pytest.CaptureFixture[str]) -> None:
    product = Product("Тест", "Описание", 100.0, 2)
    captured = capsys.readouterr()
    assert f"{type(product).__name__}(" in captured.out
    assert "'Тест'" in captured.out


def test_mixin_prints_for_subclass(capsys: pytest.CaptureFixture[str]) -> None:
    Smartphone("iPhone", "Флагман", 100000, 3, efficiency=98.5, model="15 Pro", memory=512, color="Чёрный")
    captured = capsys.readouterr()
    assert "Smartphone(" in captured.out


def test_new_product_creates_new() -> None:
    product = Product.new_product({"name": "Ноутбук", "description": "Игровой", "price": 90000.0, "quantity": 3})
    assert product.name == "Ноутбук"
    assert product.price == 90000.0
    assert product.quantity == 3


def test_new_product_merges_existing() -> None:
    existing = Product("Ноутбук", "Игровой", 90000.0, 2)
    merged = Product.new_product(
        {"name": "Ноутбук", "description": "Другое", "price": 95000.0, "quantity": 1},
        [existing],
    )
    assert merged is existing
    assert merged.quantity == 3
    assert merged.price == 95000.0


def test_new_product_keeps_lower_price() -> None:
    existing = Product("Ноутбук", "Игровой", 95000.0, 2)
    merged = Product.new_product(
        {"name": "Ноутбук", "description": "Другое", "price": 90000.0, "quantity": 1},
        [existing],
    )
    assert merged is existing
    assert merged.price == 95000.0


def test_price_setter_lowering_confirmed() -> None:
    product = Product("Тест", "Описание", 100.0, 2)
    with patch("builtins.input", return_value="y"):
        product.price = 80.0
    assert product.price == 80.0


def test_price_setter_lowering_cancelled() -> None:
    product = Product("Тест", "Описание", 100.0, 2)
    with patch("builtins.input", return_value="n"):
        product.price = 80.0
    assert product.price == 100.0


def test_product_str() -> None:
    product = Product("Тест", "Описание", 100.0, 2)
    assert str(product) == "Тест, 100.0 руб. Остаток: 2 шт."


def test_add_products_of_same_class() -> None:
    first = Product("Тест1", "Описание", 100.0, 2)
    second = Product("Тест2", "Описание", 200.0, 3)
    assert first + second == 800.0  # 100*2 + 200*3


def test_add_products_of_different_classes() -> None:
    smartphone = Smartphone("A", "Описание", 10000, 2, efficiency=90, model="M1", memory=128, color="Синий")
    product = Product("Тест", "Описание", 100.0, 2)
    with pytest.raises(TypeError):
        product + smartphone  # type: ignore[operator]


def test_smartphone_and_lawn_grass_attributes() -> None:
    smartphone = Smartphone("A", "Описание", 10000, 2, efficiency=90, model="M1", memory=128, color="Синий")
    assert smartphone.efficiency == 90
    assert smartphone.model == "M1"
    assert smartphone.memory == 128
    assert smartphone.color == "Синий"

    grass = LawnGrass("Трава", "Для газона", 500, 10, country="Россия", germination_period=7, color="Зелёный")
    assert grass.country == "Россия"
    assert grass.germination_period == 7
    assert grass.color == "Зелёный"


def test_add_product_accepts_subclasses() -> None:
    category = Category("Сад", "Всё для сада")
    smartphone = Smartphone("A", "Описание", 10000, 2, efficiency=90, model="M1", memory=128, color="Синий")
    grass = LawnGrass("Трава", "Для газона", 500, 10, country="Россия", germination_period=7, color="Зелёный")
    category.add_product(smartphone)
    category.add_product(grass)
    assert len(category.products) == 2
    assert isinstance(category.products[0], Smartphone)
    assert isinstance(category.products[1], LawnGrass)


def test_add_product_rejects_other_objects() -> None:
    category = Category("Сад", "Всё для сада")
    with pytest.raises(TypeError):
        category.add_product("строка")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        category.add_product(123)  # type: ignore[arg-type]


def test_category_str() -> None:
    product1 = Product("Тест1", "Описание", 100.0, 2)
    product2 = Product("Тест2", "Описание", 200.0, 3)
    category = Category("Сад", "Всё для сада", [product1, product2])
    assert str(category) == "Сад, количество продуктов: 5 шт."
