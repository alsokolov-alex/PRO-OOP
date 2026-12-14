from __future__ import annotations


class Product:
    """Класс товара интернет-магазина."""

    name: str
    description: str
    quantity: int

    def __init__(self, name: str, description: str, price: float, quantity: int) -> None:
        self.name = name
        self.description = description
        self.__price = price # Изменение приватности
        self.quantity = quantity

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
        return self.__price # Изменение приватности

    @price.setter
    def price(self, new_price: float) -> None:
        if new_price <= 0:
            print("Цена не должна быть нулевая или отрицательная")
        elif new_price < self.__price: # Изменение приватности
            answer = input("Цена понижается. Подтвердите изменение (y/n): ").strip().lower()
            if answer == "y":
                self.__price = new_price # Изменение приватности
            else:
                print("Изменение цены отменено")
        else:
            self.__price = new_price # Изменение приватности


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
        """Добавляет товар в приватный список товаров категории."""
        self.__products.append(product)
        Category.product_count += 1

    @property
    def products(self) -> str:
        """Возвращает список товаров категории в виде строк."""
        lines = []
        for product in self.__products:
            lines.append(f"{product.name}, {product.price} руб. Остаток: {product.quantity} шт.\n")
        return "".join(lines)
