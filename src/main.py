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
        """Возвращает сумму стоимостей продуктов одного класса."""


class ZeroQuantityProductError(Exception):
    """Исключение: попытка добавить товар с нулевым количеством."""

    def __init__(self, message: str = "Товар с нулевым количеством не может быть добавлен") -> None:
        self.message = message
        super().__init__(self.message)


class Product(BaseProduct, MixinCreationProduct):
    """Класс товара интернет-магазина."""

    name: str
    description: str
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        if quantity == 0:
            raise ValueError("Товар с нулевым количеством не может быть добавлен")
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
        """Добавляет товар в категорию, проверяя тип и количество."""
        if not isinstance(product, Product):
            raise TypeError("Можно добавлять только объекты класса Product и его наследников")
        if product.quantity == 0:
            raise ZeroQuantityProductError()
        self.__products.append(product)

    @property
    def products(self) -> list[Product]:
        return self.__products

    def middle_price(self) -> float:
        """Возвращает средний ценник товаров категории."""
        try:
            total = sum(product.price for product in self.__products)
            return total / len(self.__products)
        except ZeroDivisionError:
            return 0

    def __str__(self) -> str:
        total = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total} шт."


class Order:
    """Класс заказа."""

    def __init__(self, product: Product | None, quantity: int) -> None:
        self.product = None
        self.quantity = 0
        try:
            if quantity == 0:
                raise ZeroQuantityProductError()
            self.product = product
            self.quantity = quantity
            print("Товар добавлен в заказ")
        except ZeroQuantityProductError as e:
            print(f"Ошибка: {e}")
        finally:
            print("Обработка добавления товара завершена")

    def __str__(self) -> str:
        if self.product is None:
            return "Заказ не сформирован: товар не добавлен"
        total = self.product.price * self.quantity
        return f"Заказ: {self.product.name}, количество: {self.quantity} шт., итоговая стоимость: {total} руб."


if __name__ == "__main__":
    try:
        product_invalid = Product("Бракованный товар", "Неверное количество", 1000.0, 0)
    except ValueError:
        print("Возникла ошибка ValueError прерывающая работу программы при попытке добавить продукт с нулевым количеством")
    else:
        print("Не возникла ошибка ValueError при попытке добавить продукт с нулевым количеством")

    product1 = Product("Samsung Galaxy S23 Ultra", "256GB, Серый цвет, 200MP камера", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    product3 = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    category1 = Category("Смартфоны", "Категория смартфонов", [product1, product2, product3])

    print(category1.middle_price())

    category_empty = Category("Пустая категория", "Категория без продуктов", [])
    print(category_empty.middle_price())

    category_ok = Category("Смартфоны", "Категория смартфонов", [])
    category_ok.add_product(Product("Iphone 15", "512GB, Gray space", 210000.0, 8))
    print("Товар добавлен в категорию")

    order1 = Order(product1, 3)
    print(order1)
    order2 = Order(product1, 0)
    print(order2)
