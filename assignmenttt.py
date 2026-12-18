stock = {"popcorn": 6, "juice": 9, "nachos": 5, "candy": 8}

def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 10:
        raise ValueError("amount must be from 1 to 10")
    return amount

def sell(stock, snack, amount):
    left = stock[snack]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[snack] = left - amount

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'snack: amount'")
    parts = line.split(":")
    snack = parts[0].strip().lower()
    amount = read_amount(parts[1])
    sell(stock, snack, amount)
    sale_record = (snack, amount)
    return sale_record


sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        sale_record = handle_line(stock, line)
        snack, amount = sale_record
        sold[snack] = sold.get(snack, 0) + amount
        accepted += 1
        print(f"{line} -> sold")
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown snack {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if len(sold) == 0:
    print("Sold: none")
else:
    print("Sold:")
    for snack, amount in sold.items():
        print(f"  {snack}: {amount}")
    best = None
    best_amount = 0
    for snack, amount in sold.items():
        if amount > best_amount:
            best = snack
            best_amount = amount
    print(f"Best seller: {best} ({best_amount} portions)")

empty = []
for snack, left in stock.items():
    if left == 0:
        empty.append(snack)

if len(empty) == 0:
    print("Out of stock: none")
else:
    print(f"Out of stock: {', '.join(empty)}")
