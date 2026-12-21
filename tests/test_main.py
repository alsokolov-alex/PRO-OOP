import pytest

from main import Category, Product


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
        products_list=[existing],
    )
    assert duplicate is existing
    assert existing.quantity == 11
    assert existing.price == 230000.0


def test_new_product_duplicate_keeps_higher_price():
    existing = Product("Iphone 15", "512GB", 210000.0, 8)
    Product.new_product(
        {"name": "Iphone 15", "description": "512GB", "price": 180000.0, "quantity": 3},
        products_list=[existing],
    )
    assert existing.price == 210000.0


def test_category_initialization():
    before_count = Category.category_count
    before_products = Category.product_count
    product = Product("Iphone 15", "512GB", 210000.0, 8)
    category = Category("Смартфоны", "Описание", [product])
    assert category.name == "Смартфоны"
    assert category.description == "Мобильные телефоны"
    # геттер теперь возвращает строку со строковыми представлениями товаров
    assert isinstance(category.products, str)
    assert "Samsung Galaxy S23" in category.products
    assert "iPhone 14" in category.products


def test_products_getter_format():
    product = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    category = Category("Смартфоны", "Описание", [product])
    assert category.products == "Iphone 15, 210000.0 руб. Остаток: 8 шт.\n"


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
