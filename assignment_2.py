a = int(input("Enter the number of tiles: "))
s = 0
below = 0
inrange = 0
above = 0


def classify(b):
    if b < 98:
        return "Below range"
    elif 98 <= b <= 102:
        return "In range"
    else:
        return "Above range"


for i in range(a):
    b = int(input("Enter the tile width: "))
    s += b
    cat = classify(b)
    print(cat)
    if cat == "Below range":
        below += 1
    elif cat == "In range":
        inrange += 1
    else:
        above += 1


def calculate_average(total, count):
    return total / count


avg = calculate_average(s, a)
print(f"Total width: {s} mm")
print(f"Average width: {avg} mm")
print(f"Below range: {below}")
print(f"In range: {inrange}")
print(f"Above range: {above}")
