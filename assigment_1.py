a = input('Enter the number of sandwiches: ')
b = input('Are you a student? (yes/no): ')
c = input('Enter the money you have: ')
a = int(a)
c = int(c)
s = 0
if b == 'yes':
    if a >= 4:
        print("Price of sandwich: 6")
        s = a*6
    else:
        print("Price of sandwich: 8")
        s = a*8
else:
    if a >= 4:
        print("Price of sandwich: 8")
        s = a*8
    else:
        print("Price of sandwich: 10")
        s = a*10
if c > s:
    print(f"Total cost: {s}")
    print(f"Money left: {c-s}")
elif c == s:
    print(f"Total cost: {s}")
    print("Exactly enough money")
else:
    print(f"Price of cost: {s}")
    print(f"More money needed: {s-c}")
