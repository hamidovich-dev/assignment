days = int(input("Enter the number of days: "))
original = []
for i in range(days):
    calls = int(input("Enter the number of calls: "))
    original.append(calls)
updated = original[:]

index = int(input("Enter the index to correct: "))
new_value = int(input("Enter the new number of calls: "))
target = int(input("Enter the number of calls to search for: "))


def replace_value(updated, index, new_value):
    updated[index] = new_value
    return None


def find_first(updated, target):
    for i in range(len(updated)):
        if updated[i] == target:
            return i
    return -1


first_index = find_first(updated, target)
target_count = updated.count(target)


def summarize(updated):
    return min(updated), max(updated), sum(updated)


replace_value(updated, index, new_value)
mini, maxi, total = summarize(updated)
sorted_updated = sorted(updated)

print(f"Original: {original}")
print(f"Updated: {updated}")
print(f"Sorted: {sorted_updated}")
print(f"Minimum number of calls: {mini}")
print(f"Maximum number of calls: {maxi}")
print(f"Total number of calls: {total}")
print(f"First matching index: {first_index}")
print(f"Matching values: {target_count}")
