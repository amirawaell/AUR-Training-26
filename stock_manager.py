def load_stock(filename="stock.txt"):
    try:
        stock = {}
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) != 2:
                    raise ValueError(f"Invalid format on line {line_number}")
                name = parts[0].strip().lower()
                quantity_text = parts[1].strip()
                if not name or not quantity_text:
                    raise ValueError(f"Invalid data on line {line_number}")
                quantity = int(quantity_text)
                if quantity < 0 or name in stock:
                    raise ValueError(f"Invalid data on line {line_number}")
                stock[name] = quantity
        return stock
    except FileNotFoundError:
        print("Error: stock.txt was not found.")
        return None
    except (OSError, ValueError):
        print("Error: stock.txt is missing or has a corrupted format.")
        return None


def save_stock(stock, filename="stock.txt"):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for name, quantity in stock.items():
                file.write(f"{name},{quantity}\n")
    except OSError:
        print("Error: could not save stock.txt.")


def show_stock(stock):
    if not stock:
        print("Stock is empty.")
        return
    for item_id, (name, quantity) in enumerate(stock.items(), start=1):
        print(f"{item_id}. {name}: {quantity}")


def get_stock_name(stock, allow_new=False):
    while True:
        value = input("Enter the stock name or id: ").strip()
        if value.isdigit():
            item_id = int(value)
            names = list(stock.keys())
            if 1 <= item_id <= len(names):
                return names[item_id - 1]
            print("Invalid id.")
        else:
            name = value.lower()
            if name in stock:
                return name
            if allow_new and name:
                return name
            print("Invalid stock name.")


def get_positive_quantity(prompt):
    while True:
        value = input(prompt).strip()
        try:
            quantity = int(value)
            if quantity > 0:
                return quantity
            print("Enter a positive integer.")
        except ValueError:
            print("Invalid quantity.")


def add_stock(stock):
    show_stock(stock)
    name = get_stock_name(stock, allow_new=True)
    quantity = get_positive_quantity("Enter how much to add: ")
    stock[name] = stock.get(name, 0) + quantity
    print(f"{quantity} added to {name}.")
    show_stock(stock)


def remove_stock(stock):
    show_stock(stock)
    if not stock:
        return
    name = get_stock_name(stock)
    while True:
        quantity = get_positive_quantity("Enter how much to remove: ")
        if quantity <= stock[name]:
            stock[name] -= quantity
            print(f"{quantity} removed from {name}.")
            break
        print("Invalid quantity: stock cannot become negative.")
    show_stock(stock)


def print_menu():
    print("\n1. Add stock")
    print("2. Remove stock")
    print("3. Show stock's contents")
    print("4. Exit")


def main():
    stock = load_stock()
    if stock is None:
        return

    while True:
        print_menu()
        choice = input("Enter your choice (1/2/3/4): ").strip()

        if choice == "1":
            add_stock(stock)
        elif choice == "2":
            remove_stock(stock)
        elif choice == "3":
            show_stock(stock)
        elif choice == "4":
            save_stock(stock)
            print("Stock saved. Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
