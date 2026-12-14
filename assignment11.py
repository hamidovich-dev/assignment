stock = {"racket": 5, "gloves": 6, "cap": 8, "bottle": 4}


def read_amount(text):
    try:
        a = int(text.strip())
    except ValueError:
        raise ValueError("amount must be a whole number")
    if a < 1 or a > 6:
        raise ValueError("amount must be from 1 to 6")
    return a


def sell(stock, product, amount):
    b = stock[product]
    if amount > b:
        raise ValueError(f"only {b} left")
    stock[product] -= amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'product: amount'")
    product_name, amount_raw = line.split(':')
    product = product_name.strip().lower()
    c = read_amount(amount_raw)
    sell(stock, product, c)
    return product, c


sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break

    try:
        product, amount = handle_line(stock, line)
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown product {error}")
    else:
        sold[product] = sold.get(product, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for item, qty in sold.items():
        print(f"  {item}: {qty}")

    best_item = None
    best_qty = -1
    for item, qty in sold.items():
        if qty > best_qty:
            best_qty = qty
            best_item = item
    print(f"Best seller: {best_item} ({best_qty} pieces)")

out_of_stock = []
for product, qty in stock.items():
    if qty == 0:
        out_of_stock.append(product)
if not out_of_stock:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(out_of_stock)}")
