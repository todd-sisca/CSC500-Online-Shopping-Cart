# Online Shopping Cart

CSC500 Module 8 Portfolio Project: Final Principles of Programming Application
Todd M. Sisca, Colorado State University Global

A menu-driven Python shopping cart. `ItemToPurchase` holds one item (name, description, price, and quantity). `ShoppingCart` holds the customer's name, the date, and a list of items.

## How to run

```
python online_shopping_cart.py
```

Enter the customer's name and today's date, then choose from the menu:

| Option | Action |
|--------|--------|
| a | Add an item to the cart |
| r | Remove an item from the cart |
| c | Change an item's quantity |
| i | Output the items' descriptions |
| o | Output the shopping cart with totals |
| q | Quit |

An invalid menu letter, price, or quantity is asked for again. Removing or changing an item that is not in the cart prints a "not found" message.

## Files

- `online_shopping_cart.py`: the program
- `README.md`: this file

Tested with Python 3.11 through 3.14.
