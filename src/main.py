from abc import ABC, abstractmethod
from typing import Any


class MixinCreationProduct:
    """Миксин: при создании объекта печатает в консоль его класс и параметры."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        params = ", ".join(
            [
                *[repr(arg) for arg in args],
                *[f"{key}={value!r}" for key, value in kwargs.items()],
            ]
        )
        print(f"{type(self).__name__}({params})")
        super().__init__()


class BaseProduct(ABC):
    """Абстрактный базовый класс: общая функциональность всех продуктов."""

    name: str
    description: str
    price: float
    quantity: int

    @abstractmethod
    def __str__(self) -> str:
        """Возвращает строковое представление продукта."""

    @abstractmethod
    def __add__(self, other: object) -> float:
        """Возвращает сумму цен продуктов одного класса."""


class Product(BaseProduct, MixinCreationProduct):
    """Класс товара интернет-магазина."""

    name: str
    description: str
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        super().__init__(name, description, price, quantity)
        self.name = name
        self.description = description
        self.__price = price if price > 0 else 0
        self.quantity = quantity

    @classmethod
    def new_product(cls, params: dict, products: list["Product"] | None = None) -> "Product":
        """Создаёт товар из словаря; при совпадении имени складывает количество."""
        products = products or []
        for product in products:
            if product.name == params["name"]:
                product.quantity += params["quantity"]
                if params["price"] > product.price:
                    product.price = params["price"]
                return product
        return cls(
            params["name"],
            params["description"],
            params["price"],
            params["quantity"],
        )

    @property
    def price(self) -> float:
        """Возвращает цену товара."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        elif self.__price > new_price:
            answer = input(f"Понизить цену с {self.__price} до {new_price}? (y/n): ")
            if answer.lower() == "y":
                self.__price = new_price
        else:
            self.__price = new_price

    def __str__(self) -> str:
        return f"{self.name}, {self.__price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: object) -> float:
        if type(other) is not type(self):
            raise TypeError("Складывать можно только продукты одного класса")
        return self.__price * self.quantity + other.__price * other.quantity


class Smartphone(Product):
    """Класс смартфона."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        efficiency: float,
        model: str,
        memory: int,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.efficiency = efficiency
        self.model = model
        self.memory = memory
        self.color = color


class LawnGrass(Product):
    """Класс травы газонной."""

    def __init__(
        self,
        name: str,
        description: str,
        price: float,
        quantity: int,
        country: str,
        germination_period: int,
        color: str,
    ) -> None:
        super().__init__(name, description, price, quantity)
        self.country = country
        self.germination_period = germination_period
        self.color = color


class Category:
    """Класс категории товаров интернет-магазина."""

    name: str
    description: str

    category_count = 0
    product_count = 0

    def __init__(self, name: str, description: str, products: list | None = None) -> None:
        self.name = name
        self.description = description
        self.__products = products or []
        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """Добавляет товар в категорию, проверяя тип."""
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только объекты класса Product и его наследников")
        self.__products.append(product)

    @property
    def products(self) -> list[Product]:
        return self.__products

    def __str__(self) -> str:
        total = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total} шт."


if __name__ == "__main__":
    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    print(product1.name)
    print(product1.description)
    print(product1.price)
    print(product1.quantity)

    print(product2.name)
    print(product2.description)
    print(product2.price)
    print(product2.quantity)

    print(product3.name)
    print(product3.description)
    print(product3.price)
    print(product3.quantity)

    category1 = Category(
        "Смартфоны",
        "Смартфоны, как средство не только коммуникации, но и получения дополнительных функций" " для удобства жизни",
        [product1, product2, product3],
    )

    print(category1.name == "Смартфоны")
    print(category1.description)
    print(len(category1.products))
    print(category1.category_count)
    print(category1.product_count)

    product4 = Product('55" QLED 4K', "Фоновая подсветка", 123000.0, 7)
    category2 = Category(
        "Телевизоры",
        "Современный телевизор, который позволяет наслаждаться просмотром," " станет вашим другом и помощником",
        [product4],
    )

    print(category2.name)
    print(category2.description)
    print(len(category2.products))
    print(category2.products)

    print(Category.category_count)
    print(Category.product_count)
