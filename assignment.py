import json
from math import ceil


def parse_line(line):
    cleaned = line.rstrip("\r\n")
    parts = cleaned.split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")
    coffee = parts[0].strip().lower()
    grams_text = parts[1].strip()
    if not grams_text.isdigit():
        raise ValueError("grams must be a whole number")
    grams = int(grams_text)
    if grams < 1 or grams > 1000:
        raise ValueError("grams must be from 1 to 1000")
    return coffee, grams


def trips_needed(grams):
    return ceil(grams / 500)


def load_totals(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}


totals = load_totals("totals.json")
lines = []
found = True
try:
    with open("today.csv", "r", encoding="utf-8") as f:
        f.readline()  # skip header (line 1)
        for line in f:
            lines.append(line)
except FileNotFoundError:
    print("File today.csv not found")
    found = False
if found:
    accepted = 0
    rejected = 0
    today_grams = 0
    errors = []
    for line_no, line in enumerate(lines, start=2):
        if line.strip() == "":
            continue
        try:
            coffee, grams = parse_line(line)
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_no}: {error}")
        else:
            totals[coffee] = totals.get(coffee, 0) + grams
            today_grams += grams
            accepted += 1
    with open("errors.txt", "w", encoding="utf-8") as f:
        for err in errors:
            f.write(f"{err}\n")
    with open("totals.json", "w", encoding="utf-8") as f:
        json.dump(totals, f, indent=2)
    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(
            f"accepted: {accepted}, rejected: {rejected}, today_grams: {today_grams}\n"
        )
    print(f"Accepted orders: {accepted}")
    print(f"Rejected orders: {rejected}")
    print(
        f"Today grams: {today_grams}, trips needed: {trips_needed(today_grams)}")
    if not totals:
        print("Totals: none")
    else:
        print("Totals:")
        for coffee, grams in totals.items():
            print(f"  {coffee}: {grams}")
        top_coffee = None
        top_grams = -1
        for coffee, grams in totals.items():
            if grams > top_grams:
                top_grams = grams
                top_coffee = coffee
        print(f"Top coffee: {top_coffee} ({top_grams} grams)")
