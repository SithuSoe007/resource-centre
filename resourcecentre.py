def count_available(items):
    count = 0
    for item in items:
        if item[2] == "Yes":
            count = count + 1
    return count
def menu():
    x = -1
    #valid choices are 0 to 4
    while not 0 <= x <= 4:
        print("\n=========================================")
        print("RESOURCE CENTRE SYSTEM")
        print("1. Add items")
        print("2. Display available items")
        print("3. Loan items")
        print("4. Return items")
        print("5. Show how many items are available")
