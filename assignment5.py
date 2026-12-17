import json
from math import floor


def parse_line(line):
    parts = line.rstrip("\r\n").split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    name = parts[0].strip()
    km_text = parts[1].strip()
    if not km_text.isdigit():
        raise ValueError("km must be a whole number")
    km = int(km_text)
    if km < 1 or km > 150:
        raise ValueError("km must be from 1 to 150")
    row_entry = (name, km)
    return row_entry


def points_earned(km):
    return floor(km / 10)


def load_totals(filename):
    try:
        with open(filename) as file:
            totals_map = json.load(file)
    except FileNotFoundError:
        return {}
    return totals_map


assert parse_line("Kamola,35\n") == ("Kamola", 35)
assert parse_line(" Rustam , 80 ") == ("Rustam", 80)
assert points_earned(35) == 3
assert points_earned(40) == 4
assert points_earned(9) == 0
assert load_totals("no_such_file.json") == {}

totals = load_totals("totals.json")

lines = []
found = True
try:
    with open("today.csv") as file:
        file.readline()
        for line in file:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False

if found:
    accepted = 0
    rejected = 0
    today_km = 0
    errors = []

    for number, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue
        try:
            rider, km = parse_line(line)
            totals[rider] = totals.get(rider, 0) + km
            today_km += km
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {number}: {error}")

    with open("errors.txt", "w") as file:
        for message in errors:
            file.write(message + "\n")

    with open("totals.json", "w") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a") as file:
        file.write(f"{accepted} accepted, {rejected} rejected, {today_km} km\n")

    print(f"Accepted rides: {accepted}")
    print(f"Rejected rides: {rejected}")
    print(f"Kilometres today: {today_km}")
    print(f"Points earned: {points_earned(today_km)}")

    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for name, km in totals.items():
            print(f"  {name}: {km}")

        top_name = None
        top_km = -1
        for name, km in totals.items():
            if km > top_km:
                top_name = name
                top_km = km
        print(f"Top rider: {top_name} ({top_km} km)")
