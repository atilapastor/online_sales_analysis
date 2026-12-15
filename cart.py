from product import Product

class Cart:
    """Klasa koja upravlja korpom kupca."""
    def __init__(self):
        self.cart_items = []


    def add_to_cart(self, product, quantity=1):
            """Dodaje proizvod u korpu."""
            if not isinstance(product, Product):
                raise TypeError("Može se dodati samo objekat klase Product.")
            if quantity <= 0:
                        raise ValueError("Količina mora biti veća od nule.")
            
            for item in self.cart_items:
                    if item.name == product.name:
                        new_quantity = item.quantity + quantity
                        if new_quantity > product.quantity:
                            raise ValueError(
                                f"Nedovoljno na stanju: '{product.name}' "
                                f"(dostupno: {product.quantity})."
                            )
                        item.update_quantity(new_quantity)
                        return
             
                    if quantity > product.quantity:
                        raise ValueError(
                            f"Nedovoljno na stanju: '{product.name}' "
                            f"(dostupno: {product.quantity})."
                        )
                    self.cart_items.append(Product(product.name, product.price, quantity))


    def display_cart(self):
            """Prikazuje sve proizvode."""
            if not self.cart_items:
                print("Korpa je prazna.")
                return
            for i, item in enumerate(self.cart_items, start=1):
                print(f"--- Proizvod {i} ---")
                item.display_info()
        
    def total_price(self):
        """Vraća ukupan iznos za naplatu (cena * količina za svaku stavku)."""
        return sum(i.price * i.quantity for i in self.cart_items)