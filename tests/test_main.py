from unittest.mock import patch

import pytest

from src.main import Category, LawnGrass, Product, Smartphone


def test_smartphone_inherits_product() -> None:
    assert issubclass(Smartphone, Product)


def test_lawn_grass_inherits_product() -> None:
    assert issubclass(LawnGrass, Product)


def test_smartphone_attributes() -> None:
    phone = Smartphone("iPhone", "Флагман", 100000, 3, efficiency=98.5, model="15 Pro", memory=512, color="Чёрный")
    assert phone.efficiency == 98.5
    assert phone.model == "15 Pro"
    assert phone.memory == 512
    assert phone.color == "Чёрный"


def test_lawn_grass_attributes() -> None:
    grass = LawnGrass("Трава", "Для газона", 500, 10, country="Россия", germination_period=7, color="Зелёный")
    assert grass.country == "Россия"
    assert grass.germination_period == 7
    assert grass.color == "Зелёный"


def test_add_same_class_products() -> None:
    phone_1 = Smartphone("A", "Описание", 10000, 2, efficiency=90, model="M1", memory=128, color="Синий")
    phone_2 = Smartphone("B", "Описание", 20000, 1, efficiency=95, model="M2", memory=256, color="Белый")
    assert phone_1 + phone_2 == 40000


def test_add_different_classes_raises() -> None:
    phone = Smartphone("A", "Описание", 10000, 2, efficiency=90, model="M1", memory=128, color="Синий")
    grass = LawnGrass("Трава", "Для газона", 500, 10, country="Россия", germination_period=7, color="Зелёный")
    with pytest.raises(TypeError):
        phone + grass


def test_add_product_accepts_subclasses() -> None:
    category = Category("Сад", "Всё для сада")
    phone = Smartphone("A", "Описание", 10000, 2, efficiency=90, model="M1", memory=128, color="Синий")
    grass = LawnGrass("Трава", "Для газона", 500, 10, country="Россия", germination_period=7, color="Зелёный")
    category.add_product(phone)
    category.add_product(grass)
    assert "A" in category.products


def test_add_product_rejects_other_objects() -> None:
    with pytest.raises(TypeError):
        Category("Сад", "Всё для сада").add_product("строка")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        Category("Сад", "Всё для сада").add_product(123)  # type: ignore[arg-type]


def test_new_product_simple_creation() -> None:
    params = {
        "name": "Ноутбук",
        "description": "Игровой",
        "price": 90000,
        "quantity": 4,
    }
    product = Product.new_product(params)
    assert product.name == "Ноутбук"
    assert product.price == 90000
    assert product.quantity == 4


def test_new_product_merges_existing() -> None:
    existing = Product("Ноутбук", "Игровой", 90000, 4)
    params = {"name": "Ноутбук", "description": "Игровой", "price": 95000, "quantity": 3}
    result = Product.new_product(params, [existing])
    assert result is existing
    assert existing.quantity == 7  # 4 + 3
    assert existing.price == 95000  # остаётся более высокая цена


def test_new_product_keeps_higher_price() -> None:
    existing = Product("Ноутбук", "Игровой", 95000, 4)
    params = {"name": "Ноутбук", "description": "Игровой", "price": 90000, "quantity": 3}
    result = Product.new_product(params, [existing])
    assert result is existing
    assert existing.quantity == 7
    assert existing.price == 95000


def test_get_price_returns_value() -> None:
    product = Product("Тест", "Описание", 100.0, 1)
    assert product.price == 100.0


def test_set_price_zero_or_negative() -> None:
    product = Product("Тест", "Описание", 100.0, 1)
    product.price = -5
    assert product.price == 100.0  # цена не изменилась


def test_set_price_increase() -> None:
    product = Product("Тест", "Описание", 100.0, 1)
    product.price = 150.0
    assert product.price == 150.0


def test_set_price_decrease_confirmed() -> None:
    product = Product("Тест", "Описание", 100.0, 1)
    with patch("builtins.input", return_value="y"):
        product.price = 80.0
    assert product.price == 80.0


def test_set_price_decrease_cancelled() -> None:
    product = Product("Тест", "Описание", 100.0, 1)
    with patch("builtins.input", return_value="n"):
        product.price = 80.0
    assert product.price == 100.0  # изменение отменено


def test_product_str() -> None:
    product = Product("Тест", "Описание", 100.0, 2)
    assert str(product) == "Тест, 100.0 руб. Остаток: 2 шт."


def test_category_str() -> None:
    product_1 = Product("Товар1", "Описание", 100.0, 2)
    product_2 = Product("Товар2", "Описание", 200.0, 3)
    category = Category("Сад", "Всё для сада", [product_1, product_2])
    assert str(category) == "Сад, количество продуктов: 5 шт."


def test_products_property_returns_strings() -> None:
    product = Product("Тест", "Описание", 100.0, 2)
    category = Category("Сад", "Всё для сада", [product])
    assert "Тест" in category.products
    assert "100.0 руб." in category.products
    assert "Остаток: 2 шт." in category.products


def test_counters() -> None:
    Category("Сад", "Всё для сада")
    assert Category.category_count >= 1
    assert Category.product_count >= 0
