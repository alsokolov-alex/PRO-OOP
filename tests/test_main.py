import pytest

from src.main import Category, LawnGrass, Product, Smartphone


def test_smartphone_inherits_product() -> None:
    assert issubclass(Smartphone, Product)


def test_lawn_grass_inherits_product() -> None:
    assert issubclass(LawnGrass, Product)


def test_smartphone_attributes() -> None:
    phone = Smartphone("iPhone", "Флагман", 100000, 3,
                       efficiency=98.5, model="15 Pro", memory=512, color="Чёрный")
    assert phone.efficiency == 98.5
    assert phone.model == "15 Pro"
    assert phone.memory == 512
    assert phone.color == "Чёрный"


def test_lawn_grass_attributes() -> None:
    grass = LawnGrass("Трава", "Для газона", 500, 10,
                      country="Россия", germination_period=7, color="Зелёный")
    assert grass.country == "Россия"
    assert grass.germination_period == 7
    assert grass.color == "Зелёный"


def test_add_same_class_products() -> None:
    phone_1 = Smartphone("A", "Описание", 10000, 2,
                         efficiency=90, model="M1", memory=128, color="Синий")
    phone_2 = Smartphone("B", "Описание", 20000, 1,
                         efficiency=95, model="M2", memory=256, color="Белый")
    assert phone_1 + phone_2 == 40000


def test_add_different_classes_raises() -> None:
    phone = Smartphone("A", "Описание", 10000, 2,
                       efficiency=90, model="M1", memory=128, color="Синий")
    grass = LawnGrass("Трава", "Для газона", 500, 10,
                      country="Россия", germination_period=7, color="Зелёный")
    with pytest.raises(TypeError):
        phone + grass


def test_add_product_accepts_subclasses() -> None:
    category = Category("Сад", "Всё для сада")
    phone = Smartphone("A", "Описание", 10000, 2,
                       efficiency=90, model="M1", memory=128, color="Синий")
    grass = LawnGrass("Трава", "Для газона", 500, 10,
                      country="Россия", germination_period=7, color="Зелёный")
    category.add_product(phone)
    category.add_product(grass)
    assert "A" in category.products[0]


def test_add_product_rejects_other_objects() -> None:
    category = Category("Сад", "Всё для сада")
    with pytest.raises(TypeError):
        category.add_product("строка")  # type: ignore[arg-type]
    with pytest.raises(TypeError):
        category.add_product(123)  # type: ignore[arg-type]
