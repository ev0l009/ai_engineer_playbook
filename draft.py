from dataclasses import dataclass, field, InitVar
from typing import Self


@dataclass
class Product:
    product_id: InitVar[str]
    name: InitVar[str]
    price: InitVar[float]
    stock_quantity: InitVar[int]

    _product_id: str = field(init=False, repr=False)
    _name: str = field(init=False, repr=False)
    _price: float = field(init=False, repr=False)
    _stock_quantity: int = field(init=False, repr=False)

    def __post_init__(self, product_id, name, price, stock_quantity):
        if not isinstance(product_id, str) or not product_id.strip():
            raise ValueError("Product ID must be a non-empty string.")

        self._product_id = product_id.strip()
        self.name = name
        self.price = price
        self.stock_quantity = stock_quantity

    @property
    def product_id(self) -> str:
        return self._product_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Product name cannot be empty.")
        self._name = value.strip()

    @property
    def price(self) -> float:
        return self._price

    @price.setter
    def price(self, value: float):
        if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
            raise ValueError("Price must be positive.")
        self._price = float(value)

    @property
    def stock_quantity(self) -> int:
        return self._stock_quantity

    @stock_quantity.setter
    def stock_quantity(self, value: int):
        if type(value) is not int or value < 0:
            raise ValueError("Stock quantity cannot be negative.")
        self._stock_quantity = value

    @property
    def is_available(self) -> bool:
        return self.stock_quantity > 0

    @property
    def stock_value(self) -> float:
        return self.price * self.stock_quantity


@dataclass
class Inventory:
    products: list[Product] = field(default_factory=list)

    def __post_init__(self):
        if not isinstance(self.products, list):
            raise ValueError("Products must be a list.")

        for product in self.products:
            if not isinstance(product, Product):
                raise ValueError("Only valid product instances can be added.")

        ids = [p.product_id for p in self.products]

        if len(ids) != len(set(ids)):
            raise ValueError("Duplicate product IDs are not allowed.")

    def add_product(self, product: Product) -> Self:
        if not isinstance(product, Product):
            raise ValueError("Only valid product instances can be added.")

        if any(p.product_id == product.product_id for p in self.products):
            raise ValueError("Duplicate product IDs are not allowed.")

        self.products.append(product)
        return self

    def remove_product(self, product_id: str) -> Self:
        if not isinstance(product_id, str) or not product_id.strip():
            raise ValueError("Product ID must be a non-empty string.")

        product_id = product_id.strip()

        for index, product in enumerate(self.products):
            if product.product_id == product_id:
                self.products.pop(index)
                return self

        raise ValueError(f"No product with ID [{product_id}] exists.")

    def get_product(self, product_id: str) -> Product:
        if not isinstance(product_id, str) or not product_id.strip():
            raise ValueError("Product ID must be a non-empty string.")

        product_id = product_id.strip()

        for product in self.products:
            if product.product_id == product_id:
                return product

        raise ValueError(f"No product with ID [{product_id}] exists.")

    @property
    def total_inventory_value(self) -> float:
        return sum(product.stock_value for product in self.products)

    @property
    def product_count(self) -> int:
        return len(self.products)


inventory = Inventory()

laptop = Product("P001", "Laptop", 1500, 10)
mouse = Product("P002", "Mouse", 25, 50)
keyboard = Product("P003", "Keyboard", 75, 0)

inventory.add_product(laptop).add_product(mouse).add_product(keyboard)

print(inventory.product_count)          # 3
print(inventory.total_inventory_value)  # 16250.0

print(laptop.is_available)              # True
print(keyboard.is_available)            # False

print(inventory.get_product("P002").name)  # Mouse

inventory.remove_product("P003")

print(inventory.product_count)          # 2
inventory.products = "Invalid"
print(inventory.products)