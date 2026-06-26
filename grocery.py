grocery = []

while True:
    try:
        items = input().upper()
        grocery.append(items)

    except EOFError:
        break


for items in sorted(set(grocery)):
    print(grocery.count(items),items)



