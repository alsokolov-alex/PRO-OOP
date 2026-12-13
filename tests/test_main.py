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
    assert Category.category_count == before_count + 1
    assert Category.product_count == before_products + 1


def test_add_product_increments_counter():
    before = Category.product_count
    category = Category("Смартфоны", "Описание", [])
    new_product = Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)
    category.add_product(new_product)  # ← эта строка у вас пропущена
    assert Category.product_count == before + 1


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


def test_category_counts_products_on_init():
    before = Category.product_count
    Category("Смартфоны", "Описание", [Product("A", "d", 10.0, 1)])
    assert Category.product_count == before + 1
