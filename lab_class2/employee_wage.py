name = input("Enter the name of the employee:")
worked_hrs = float(input("Enter the number of hours worked: "))
if worked_hrs > 40:
    overtime = worked_hrs - 40
    regular_wage = 40 * 22
    ot_wage = overtime * 22 * 1.5
else:
    overtime = 0
    ot_wage = 0
    regular_wage = worked_hrs * 22
total_wage = ot_wage + regular_wage
print(f"Employee Name: {name}")
print(f"Regular pay: £{regular_wage:.2f}")
print(f"Overtime pay: £{ot_wage:.2f}")
print(f"Total wage: £{total_wage:.2f}")
