from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop", 899.99, 15))
    manager.add_product(Product("Miš", 19.50, 50))
    manager.add_product(Product("Tastatura", 45.00, 30))
    manager.add_product(Product("Monitor", 249.90, 20))




if __name__ == "__main__":
    main()