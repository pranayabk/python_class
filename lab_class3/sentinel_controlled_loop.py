money = int(input("Enter the amount of money you would like to add(-1 to quit):"))
total = 0
times_money_added = 0
while money != -1: 
    total += money
    times_money_added += 1
    money = int(input("Enter the amount of money you would like to add(-1 to quit):"))
print(f"The total is {total}.")