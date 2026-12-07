"""Online Shopping Cart: CSC500 Module 8 Portfolio Project.

This is the final version of the Module 4 and Module 6 milestones.
ItemToPurchase holds one item, ShoppingCart keeps a list of them, and
print_menu() runs the menu (a, r, c, i, o, q) until the user enters q.

The example purchases are classroom supplies named for my research
program (RHD, FDD, and FAP). The program itself is an ordinary shopping
cart, not a physics simulation.
"""

from __future__ import annotations

import math


def format_money(amount: float) -> str:
    """Return an amount with two decimal places, for example 12.75."""
    return f"{amount:,.2f}"


class ItemToPurchase:
    """An item, its description, and the number of units being purchased."""

    def __init__(
        self, item_name: str = "none", item_price: float = 0.0,
        item_quantity: int = 0, item_description: str = "none",
    ) -> None:
        self.item_name = item_name
        self.item_price = item_price
        self.item_quantity = item_quantity
        self.item_description = item_description

    def get_item_total(self) -> float:
        """Return price times quantity for this item."""
        return self.item_price * self.item_quantity

    def print_item_cost(self) -> None:
        """Print one line, for example: FAP Audit Binder 3 @ $2.25 = $6.75"""
        print(
            f"{self.item_name} {self.item_quantity} "
            f"@ ${format_money(self.item_price)} "
            f"= ${format_money(self.get_item_total())}"
        )

    def print_item_description(self) -> None:
        """Print the item name and its description."""
        print(f"{self.item_name}: {self.item_description}")


class ShoppingCart:
    """A customer's cart: name, date, and a list of ItemToPurchase objects."""

    def __init__(
        self, customer_name: str = "none",
        current_date: str = "January 1, 2020",
    ) -> None:
        self.customer_name = customer_name
        self.current_date = current_date
        self.cart_items: list[ItemToPurchase] = []

    def find_item(self, item_name: str) -> ItemToPurchase | None:
        """Return the cart item with this name, or None if there is none."""
        for item in self.cart_items:
            if item.item_name == item_name:
                return item
        return None

    def add_item(self, item: ItemToPurchase) -> None:
        """Add an ItemToPurchase object to the cart."""
        self.cart_items.append(item)

    def remove_item(self, item_name: str) -> None:
        """Remove the item with this name, or say that it is not there."""
        item = self.find_item(item_name)
        if item is None:
            print("Item not found in cart. Nothing removed.")
        else:
            self.cart_items.remove(item)

    def modify_item(self, item: ItemToPurchase) -> None:
        """Copy each non-default attribute of item onto the cart item."""
        target = self.find_item(item.item_name)
        if target is None:
            print("Item not found in cart. Nothing modified.")
            return
        if item.item_description != "none":
            target.item_description = item.item_description
        if item.item_price != 0.0:
            target.item_price = item.item_price
        if item.item_quantity != 0:
            target.item_quantity = item.item_quantity

    def get_num_items(self) -> int:
        """Return the total quantity of all items in the cart."""
        return sum(item.item_quantity for item in self.cart_items)

    def get_cost_of_cart(self) -> float:
        """Return the total cost of all items in the cart."""
        return sum(item.get_item_total() for item in self.cart_items)

    def print_header(self) -> None:
        """Print the customer name and date line."""
        print(f"{self.customer_name}'s Shopping Cart - {self.current_date}")

    def print_total(self) -> None:
        """Print the item count, each item cost, and the cart total."""
        self.print_header()
        print(f"Number of Items: {self.get_num_items()}\n")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        for item in self.cart_items:
            item.print_item_cost()
        print(f"\nTotal: ${format_money(self.get_cost_of_cart())}")

    def print_descriptions(self) -> None:
        """Print the description of every item in the cart."""
        self.print_header()
        print("\nItem Descriptions")
        if not self.cart_items:
            print("SHOPPING CART IS EMPTY")
        for item in self.cart_items:
            item.print_item_description()


# Input helpers: ask again until the answer is valid.

def read_name(prompt: str) -> str:
    """Ask until the user enters a name that is not blank."""
    while True:
        name = input(prompt).strip()
        if name:
            return name
        print("Item name cannot be blank.")


def read_price(prompt: str) -> float:
    """Ask until the user enters a finite price of zero or more."""
    while True:
        answer = input(prompt).strip()
        try:
            price = float(answer)
            if math.isfinite(price) and price >= 0:
                return price
        except ValueError:
            pass
        print("Please enter a nonnegative, finite price (for example, 2.25).")


def read_quantity(prompt: str) -> int:
    """Ask until the user enters a whole number greater than zero."""
    while True:
        answer = input(prompt).strip()
        try:
            quantity = int(answer)
            if quantity > 0:
                return quantity
        except ValueError:
            pass
        print("Please enter a whole number greater than zero.")


# One function for each menu option.

def add_item_option(cart: ShoppingCart) -> None:
    """Menu option a: read a new item and add it to the cart."""
    print("ADD ITEM TO CART")
    name = read_name("Enter the item name:\n")
    description = input("Enter the item description:\n").strip() or "none"
    price = read_price("Enter the item price:\n")
    quantity = read_quantity("Enter the item quantity:\n")
    cart.add_item(ItemToPurchase(name, price, quantity, description))


def remove_item_option(cart: ShoppingCart) -> None:
    """Menu option r: remove an item by name."""
    print("REMOVE ITEM FROM CART")
    cart.remove_item(input("Enter name of item to remove:\n").strip())


def change_quantity_option(cart: ShoppingCart) -> None:
    """Menu option c: change the quantity of an item."""
    print("CHANGE ITEM QUANTITY")
    name = input("Enter the item name:\n").strip()
    quantity = read_quantity("Enter the new quantity:\n")
    # A temporary item carries only the name and the new quantity, so
    # modify_item() changes the quantity and leaves everything else alone.
    cart.modify_item(ItemToPurchase(item_name=name, item_quantity=quantity))


def descriptions_option(cart: ShoppingCart) -> None:
    """Menu option i: print the item descriptions."""
    print("OUTPUT ITEMS' DESCRIPTIONS")
    cart.print_descriptions()


def output_cart_option(cart: ShoppingCart) -> None:
    """Menu option o: print the shopping cart."""
    print("OUTPUT SHOPPING CART")
    cart.print_total()


MENU_TEXT = """MENU
a - Add item to cart
r - Remove item from cart
c - Change item quantity
i - Output items' descriptions
o - Output shopping cart
q - Quit
"""

# A dictionary maps each menu letter to the function that handles it.
MENU_ACTIONS = {
    "a": add_item_option,
    "r": remove_item_option,
    "c": change_quantity_option,
    "i": descriptions_option,
    "o": output_cart_option,
}


def print_menu(cart: ShoppingCart) -> None:
    """Show the menu and run options until the user enters q."""
    while True:
        print("\n" + MENU_TEXT)
        choice = input("Choose an option:\n").strip().lower()
        # An invalid letter is asked for again, without reprinting the menu.
        while choice != "q" and choice not in MENU_ACTIONS:
            choice = input("Choose an option:\n").strip().lower()
        if choice == "q":
            break
        MENU_ACTIONS[choice](cart)


def main() -> None:
    """Read the customer name and date, then run the menu."""
    customer_name = input("Enter customer's name:\n").strip()
    current_date = input("Enter today's date:\n").strip()
    print(f"\nCustomer name: {customer_name}")
    print(f"Today's date: {current_date}")
    print_menu(ShoppingCart(customer_name, current_date))


if __name__ == "__main__":
    main()
