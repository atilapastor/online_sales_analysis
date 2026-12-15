class Product:
    """Klasa koja predstavlja proizvod sa nazivom, cenom i količinom."""
 
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
 
    def display_info(self):
        """Prikazuje informacije o proizvodu."""
        print(f"Naziv: {self.name}")
        print(f"Cena: {self.price:.2f}")
        print(f"Količina: {self.quantity}")
 
    def update_quantity(self, new_quantity):
        """Ažurira količinu proizvoda na novu vrednost."""
        if new_quantity < 0:
            raise ValueError("Količina ne može biti negativna.")
        self.quantity = new_quantity