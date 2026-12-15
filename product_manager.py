from product import Product
    
    
class ProductManager:
    """Klasa za upravljanje listom dostupnih proizvoda."""
    
    def __init__(self):
        self.products = []
    
    def add_product(self, product):
        """Dodaje proizvod u listu."""
        if not isinstance(product, Product):
            raise TypeError("Može se dodati samo objekat klase Product.")
        self.products.append(product)

    def remove_product(self, name):
        """Uklanja proizvod prema imenu (bez razlike u velikim i malim slovima).

        Vraća True ako je proizvod uklonjen, a False ako nije pronađen.
        """
        for product in self.products:
            if product.name.lower() == name.lower():
                self.products.remove(product)
                return True
        return False

    
    def display_all_products(self):
        """Prikazuje sve proizvode."""
        if not self.products:
            print("Nema dostupnih proizvoda.")
            return
        for i, product in enumerate(self.products, start=1):
            print(f"--- Proizvod {i} ---")
            product.display_info()
    
    def total_value(self):
        """Vraća ukupnu vrednost svih proizvoda (cena * količina)."""
        return sum(p.price * p.quantity for p in self.products)
    
    def display_total_value(self):
        """Prikazuje ukupnu vrednost svih proizvoda."""
        print(f"Ukupna vrednost svih proizvoda: {self.total_value():.2f}")