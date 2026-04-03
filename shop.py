class Product:
    def __init__(self, name, price):
        if price>0:
            self.name=name
            self.price=price

    def discount(self, percent):
        return Product(self.name, self.price*percent/100)
    def __str__(self):
        return f"{self.name}: {self.price} rub."
class DigitalProduct(Product):
    def __init__(self, name, price, size):
        super().__init__(name,price)
        self.size = size
    def download_info(self):
        return f"Скачать:{self.name} ({self.size}МБ) "
class PhysicalProduct(Product):
    def __init__(self, name, price, weight):
        super().__init__(name,price)
        self.weight=weight
        self.shipping_cost=self.weight*50
        self.total_price=self.shipping_cost+self.price
class cart():
    def __init__(self):
        self.products = []
    def add(self, product):
        self.products.append(product)
    def remove(self, product):
        self.products.remove(product)
    def total(self):
        total_sum = 0
        for product in self.products:
            if isinstance(product, PhysicalProduct):
                total_sum += product.total_price
            else:
                total_sum += product.price
        return total_sum
    def __len__(self):
        return len(self.products)
    def __str__(self):
        return f"Товары в корзине:{[str(p) for p in self.products]}, общая цена: {self.total()}"
# Создаём товары
phone = DigitalProduct("Смартфон", 20000, 128)
book = PhysicalProduct("Книга", 500, 1)
chair = PhysicalProduct("Стул", 3000, 10)
cart = cart()
cart.add(phone)
cart.add(book)
cart.add(chair)
cart.remove(phone)
print(cart)