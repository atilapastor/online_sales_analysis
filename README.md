# Upravljanje proizvodima i korpom

Jednostavan Python projekat koji demonstrira osnove objektno orijentisanog programiranja kroz upravljanje proizvodima u inventaru i korpom kupca.

## Struktura projekta

| Datoteka | Opis |
|---|---|
| `product.py` | Klasa `Product` – jedan proizvod |
| `product_manager.py` | Klasa `ProductManager` – upravljanje listom dostupnih proizvoda |
| `cart.py` | Klasa `Cart` – korpa kupca |
| `main.py` | Primer upotrebe svih klasa |

## Klase i funkcionalnosti

### `Product`

Predstavlja jedan proizvod.

**Atributi:** `name`, `price`, `quantity`

**Metodi:**
- `display_info()` – prikazuje naziv, cenu i količinu proizvoda.
- `update_quantity(new_quantity)` – ažurira količinu proizvoda. Baca `ValueError` ako je nova količina negativna.

### `ProductManager`

Upravlja listom svih dostupnih proizvoda.

**Atributi:** `products` – lista objekata klase `Product`

**Metodi:**
- `add_product(product)` – dodaje proizvod u listu. Baca `TypeError` ako objekat nije klase `Product`.
- `remove_product(name)` – uklanja proizvod prema imenu (bez razlike između velikih i malih slova). Vraća `True` ako je proizvod uklonjen, a `False` ako nije pronađen.
- `display_all_products()` – prikazuje sve proizvode.
- `total_value()` – vraća ukupnu vrednost inventara (cena × količina za svaki proizvod).
- `display_total_value()` – prikazuje ukupnu vrednost inventara.

### `Cart`

Upravlja korpom kupca.

**Atributi:** `cart_items` – lista proizvoda u korpi

**Metodi:**
- `add_to_cart(product, quantity=1)` – dodaje proizvod u korpu u traženoj količini. Ako je proizvod već u korpi, količina se uvećava. Baca `ValueError` ako je količina manja od 1 ili veća od količine na stanju, odnosno `TypeError` ako objekat nije klase `Product`.
- `total_price()` – vraća ukupan iznos za naplatu.
- `display_cart()` – prikazuje sadržaj korpe i ukupan iznos za naplatu.

Stavke u korpi su nove instance klase `Product` sa količinom koju je kupac izabrao, pa se količina na stanju originalnog proizvoda ne menja.

## Pokretanje

Potreban je Python 3. Sve datoteke moraju biti u istom folderu.

```bash
python main.py
```

Program kreira `ProductManager`, dodaje nekoliko proizvoda, prikazuje ih zajedno sa ukupnom vrednošću inventara, zatim u korpu dodaje tri nasumično odabrana proizvoda i ispisuje sadržaj korpe i iznos za naplatu.

## Primer upotrebe

```python
from cart import Cart
from product import Product
from product_manager import ProductManager

manager = ProductManager()
manager.add_product(Product("Laptop", 899.99, 10))
manager.add_product(Product("Miš", 19.50, 50))

cart = Cart()
cart.add_to_cart(manager.products[0], 1)
cart.display_cart()
```