from product import Product
from product_manager import ProductManager
from cart import Cart
import random


def main():
    manager = ProductManager()

    manager.add_product(Product("Laptop", 899.99, 15))
    manager.add_product(Product("Miš", 19.50, 50))
    manager.add_product(Product("Tastatura", 45.00, 30))
    manager.add_product(Product("Monitor", 249.90, 20))




    cart = Cart()

    for product in random.sample(manager.products, 3):
        cart.add_to_cart(product, 1)
    
    print("\n=== Sadržaj korpe ===")
    cart.display_cart()




if __name__ == "__main__":
    main()