from __future__ import annotations


class Product:
    """Класс товара интернет-магазина."""

    name: str
    description: str
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        self.name = name
        self.description = description
        self.__price = price  # изменение приватности
        self.quantity = quantity

    def __str__(self) -> str:
        return f"{self.name}, {self.price} руб. Остаток: {self.quantity} шт."

    def __add__(self, other: "Product") -> float:
        """Складывать можно только товары одного и того же класса."""
        if type(other) is not type(self):
            raise TypeError("Складывать можно только товары одного класса")
        return self.price * self.quantity + other.price * other.quantity

    @classmethod
    def new_product(cls, params: dict, products_list: "list[Product]" | None = None) -> "Product":
        """Создаёт товар из словаря. Если передан список товаров и в нём есть
        товар с таким же названием, количество товаров складывается,
        а остаётся более высокая цена."""
        name = params["name"]
        description = params.get("description", "")
        price = params["price"]
        quantity = params["quantity"]

        if products_list is not None:
            for product in products_list:
                if product.name == name:
                    product.quantity += quantity
                    product.price = max(product.price, price)
                    return product

        return cls(name, description, price, quantity)

    @property
    def price(self) -> float:
        """Возвращает цену товара."""
        return self.__price

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        elif new_price < self.__price:
            answer = input("Цена понижается. Подтвердите изменение (y/n): ").strip().lower()
            if answer == "y":
                self.__price = new_price
            else:
                print("Изменение цены отменено")
        else:
            self.__price = new_price


class Smartphone(Product):
    """Класс смартфона — наследник Product."""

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
    """Класс газонной травы — наследник Product."""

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

    def __init__(self, name: str, description: str, products: list["Product"] | None = None) -> None:
        self.name = name
        self.description = description
        self.__products = products if products is not None else []

        Category.category_count += 1
        Category.product_count += len(self.__products)

    def add_product(self, product: Product) -> None:
        """Добавляет товар в приватный список товаров категории.

        Товаром может быть только объект Product или его наследник.
        """
        if not isinstance(product, Product):
            raise TypeError(
                "Добавлять можно только объекты класса Product и его наследников"
            )
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Возвращает список товаров категории в виде строк."""
        return "\n".join(f"{product}" for product in self.__products)

    def __str__(self) -> str:
        total_quantity = sum(product.quantity for product in self.__products)
        return f"{self.name}, количество продуктов: {total_quantity} шт."


if __name__ == "__main__":
    smartphone_1 = Smartphone(
        "Samsung Galaxy C23 Ultra",
        "256GB, Серый цвет, 200MP камера",
        180000,
        5,
        efficiency=95.5,
        model="C23 Ultra",
        memory=256,
        color="Серый",
    )
    grass_1 = LawnGrass(
        "Газонная трава",
        "Элитная трава для газона",
        500.0,
        20,
        country="Россия",
        germination_period=7,
        color="Зелёный",
    )

    # сумма одинаковых классов работает
    print(smartphone_1 + smartphone_1)  # 360000

    # сложение разных классов падает с TypeError
    try:
        smartphone_1 + grass_1
    except TypeError as e:
        print(f"Ошибка: {e}")

    # добавление в категорию
    category = Category("Электроника", "Техника")
    category.add_product(smartphone_1)  # ок
    try:
        category.add_product("не продукт")  # type: ignore[arg-type]
    except TypeError as e:
        print(f"Ошибка: {e}")
