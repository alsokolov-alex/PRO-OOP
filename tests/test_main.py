"""Тесты модуля src.main."""

from collections.abc import Iterator
from unittest.mock import patch

import pytest

from src.main import BaseProduct, Category, LawnGrass, Order, Product, Smartphone, ZeroQuantityProductError


def test_product_initialization():
    product = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    assert product.name == "Iphone 15"
    assert product.description == "512GB, Gray space"
    assert product.price == 210000.0
    assert product.quantity == 8


def test_new_product_creates_instance():
    product = Product.new_product(
        {"name": "Samsung Galaxy S23 Ultra", "description": "256GB", "price": 180000.0, "quantity": 5}
    )
    assert isinstance(product, Product)
    assert product.name == "Samsung Galaxy S23 Ultra"
    assert product.quantity == 5


def test_new_product_merges_duplicate():
    existing = Product("Iphone 15", "512GB", 210000.0, 8)
    duplicate = Product.new_product(
        {"name": "Iphone 15", "description": "512GB", "price": 230000.0, "quantity": 3},
        products=[existing],
    )
    assert duplicate is existing
    assert existing.quantity == 11
    assert existing.price == 230000.0


def test_new_product_duplicate_keeps_higher_price():
    existing = Product("Iphone 15", "512GB", 210000.0, 8)
    Product.new_product(
        {"name": "Iphone 15", "description": "512GB", "price": 180000.0, "quantity": 3},
        products=[existing],
    )
    assert existing.price == 210000.0


def test_category_initialization():
    before_count = Category.category_count
    before_products = Category.product_count
    product = Product("Iphone 15", "512GB", 210000.0, 8)
    category = Category("Смартфоны", "Описание", [product])
    assert category.name == "Смартфоны"
    assert category.description == "Описание"
    assert isinstance(category.products, list)
    assert category.products == [product]
    assert Category.category_count == before_count + 1
    assert Category.product_count == before_products + 1


def test_products_getter_returns_list():
    product = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    category = Category("Смартфоны", "Описание", [product])
    assert category.products == [product]


def test_products_attribute_is_private():
    category = Category("Смартфоны", "Описание")
    with pytest.raises(AttributeError):
        _ = category.__products


def test_price_setter_positive():
    product = Product("Iphone 15", "512GB", 210000.0, 8)
    product.price = 220000.0
    assert product.price == 220000.0


def test_price_setter_zero(capsys):
    product = Product("Iphone 15", "512GB", 210000.0, 8)
    product.price = 0
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 210000.0


def test_price_setter_negative(capsys):
    product = Product("Iphone 15", "512GB", 210000.0, 8)
    product.price = -100
    captured = capsys.readouterr()
    assert "Цена не должна быть нулевая или отрицательная" in captured.out
    assert product.price == 210000.0


def test_price_decrease_confirmed(monkeypatch):
    product = Product("Iphone 15", "512GB", 210000.0, 8)
    monkeypatch.setattr("builtins.input", lambda _: "y")
    product.price = 200000.0
    assert product.price == 200000.0


def test_price_decrease_declined(monkeypatch, capsys):
    product = Product("Iphone 15", "512GB", 210000.0, 8)
    monkeypatch.setattr("builtins.input", lambda _: "n")
    product.price = 200000.0
    assert product.price == 210000.0


def test_category_empty_products() -> None:
    before_products = Category.product_count
    category = Category("Пусто", "Нет товаров", [])
    assert category.products == []
    assert Category.product_count == before_products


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


# ---------- Новая функциональность (домашка 17.1) ----------


def test_product_zero_quantity_raises_valueerror() -> None:
    with pytest.raises(ValueError):
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)  # type: ignore[arg-type]


def test_product_zero_quantity_message() -> None:
    with pytest.raises(ValueError, match="Товар с нулевым количеством не может быть добавлен"):
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)  # type: ignore[arg-type]


def test_product_zero_quantity_no_mixin_print(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(ValueError):
        Product("Бракованный товар", "Неверное количество", 1000.0, 0)  # type: ignore[arg-type]
    captured = capsys.readouterr()
    assert "Бракованный товар" not in captured.out


def test_middle_price() -> None:
    p1 = Product("Товар 1", "Описание", 100.0, 5)
    p2 = Product("Товар 2", "Описание", 300.0, 2)
    category = Category("Тест", "Категория", [p1, p2])
    assert category.middle_price() == 200.0


def test_middle_price_empty_category_returns_zero() -> None:
    category = Category("Пустая", "Категория без товаров", [])
    assert category.middle_price() == 0


def test_middle_price_single_product() -> None:
    product = Product("Один", "Описание", 250.0, 1)
    category = Category("Тест", "Категория", [product])
    assert category.middle_price() == 250.0


def test_zero_quantity_custom_exception_raised() -> None:
    with pytest.raises(ZeroQuantityProductError, match="Товар с нулевым количеством не может быть добавлен"):
        raise ZeroQuantityProductError()


def test_add_product_rejects_zero_quantity(capsys: pytest.CaptureFixture[str]) -> None:
    category = Category("Тест", "Категория")
    product = Product("Товар", "Описание", 100.0, 1)
    product.quantity = 0
    with pytest.raises(ZeroQuantityProductError):
        category.add_product(product)
    captured = capsys.readouterr()
    assert "Товар с нулевым количеством не может быть добавлен" in captured.out
    assert "Обработка добавления товара завершена" in captured.out
    assert len(category.products) == 0


def test_add_product_success_messages(capsys: pytest.CaptureFixture[str]) -> None:
    category = Category("Тест", "Категория")
    product = Product("Товар", "Описание", 100.0, 3)
    category.add_product(product)
    captured = capsys.readouterr()
    assert "Товар добавлен в категорию" in captured.out
    assert "Обработка добавления товара завершена" in captured.out
    assert category.products == [product]


def test_order_success(capsys: pytest.CaptureFixture[str]) -> None:
    product = Product("Товар", "Описание", 100.0, 5)
    order = Order(product, 2)
    captured = capsys.readouterr()
    assert "Товар добавлен в заказ" in captured.out
    assert "Обработка добавления товара завершена" in captured.out
    assert order.quantity == 2
    assert str(order) == "Заказ: Товар, количество: 2 шт., стоимость: 200.0 руб."


def test_order_zero_quantity(capsys: pytest.CaptureFixture[str]) -> None:
    product = Product("Товар", "Описание", 100.0, 5)
    order = Order(product, 0)
    captured = capsys.readouterr()
    assert "Товар с нулевым количеством не может быть добавлен" in captured.out
    assert "Обработка добавления товара завершена" in captured.out
    assert order.product is None
    assert order.quantity == 0
    assert str(order) == "Заказ не сформирован: товар не добавлен"
