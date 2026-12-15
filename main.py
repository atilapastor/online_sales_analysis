from product import Product
from product_manager import ProductManager


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop", 899.99, 10))
    manager.add_product(Product("Miš", 19.50, 50))
    manager.add_product(Product("Tastatura", 45.00, 25))
    manager.add_product(Product("Monitor", 249.90, 15))

    print("=== Svi proizvodi ===")
    manager.display_all_products()

    print()
    manager.display_total_value()


if __name__ == "__main__":
    main()