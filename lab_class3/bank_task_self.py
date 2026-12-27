# Option 1: Make a Deposit
#  Option 2: Make a Withdrawal
#  Option 3: Obtain a Balance
#  Option 4: Quit
# a) First the program asks the user for his/her name.
# b) The user can make many interactions as they wish until they decide to quit by pressing Q or
# q from the keyboard. (Hint: while loop)
# c) Assume that the account initially has a balance of £1000.
# d) If the user tries to withdraw an amount more than the total balance, the program should print
# ‘It is not possible to withdraw beyond the account balance.
# e) Ask the user to select from the menu options.
# f) Make sure the user enters a proper menu number.
# g) If option one is selected, allow the addition of funds to the balance.
# h) If option two is selected, subtract the amount from the balance.
# i) If option three is selected, display the total balance of the checking account.
name = str(input("Enter your name: "))
print(f"Hi {name}, how can we help you today.")
print("Option 1: Make a Deposit")
print("Option 2: Make a Withdrawal")
print("Option 3: Obtain a Balance")
print("Option 4: Quit")
bal = 1000
while True:
    user_input = input("Enter a number between (1-4):")
    if user_input == 1:
        deposite_amount = int(input("Enter the amount you would like to deposite:"))
        print(f"{name}, your current balance is {bal + deposite_amount}.")
    elif user_input == 2:
        withdraw_amount = int(input("Enter the amount you would like to withdraw:"))
        if withdraw_amount > bal:
            print("You cannot withdraw more than the balance amount.")
        else:
            final_bal = bal - withdraw_amount
            print(f"The final balance after withdrawl is {final_bal}.")
    elif user_input == 3:
        print(f"Your current balance is {bal}.")
    elif user_input == 4:
        print("Goodbye.")
        break
    else:
        print("Invalid option please enter options (1, 2, 3 or 4)")
        