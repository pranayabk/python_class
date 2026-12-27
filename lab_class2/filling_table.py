amount_1 = float(input("Enter amount_1:"))
amount_2 = float(input("Enter amount_2:"))
amount_1 *= 0.8
amount_2 *= 0.9
tax = amount_1*0.3 + amount_2*0.2
total = amount_1 + amount_2 + tax
print(f"Tax: ${tax}.  ")
print(f"Total Cost: ${total}.")