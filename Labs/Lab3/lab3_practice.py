#@author: Dr. Syed Attique Shah
# Tip: There are different example programs here for you to practice.
# Remove the comments ''' before and after each program to run it.
# Reapply ''' once you are done with the program. 

'''
# While Loop example 1

n = 3
while n > 0:
    print(n + 1)
    n -= 1
else:
    print(n)
'''


'''
# While Loop example 2

a=10
while(a>0):
    print(a)
    a-=2
else:
    print("Reached 0, So I am printing this line")
'''


'''
# While Loop example 3

i = 0
total = 0
while i < 4:
    total = total + i
    i = i + 1
    print(i , total)
print("Here I will run my remaining program")
'''



'''
# For Loop Example 1

for x in range(3, 8, 2):
 print(x, end='  ')
'''



'''
# For Loop Example 2
# For basic example with characters

text = "Birmingham"

for ch in text:
    print(ch)
'''


'''
# For Loop Example 3

activity = input("Where are you now?: ")
print("We are in the '", end=" ")
for ch in activity:
    print(ch + "***", end="")
print(" ' ")
'''



'''
# For Loop Example 4
num= int(input("Enter a number to get its multiplication table: "))

for count in range(1,11):
    mul=num*count
    print(num, "x", count, "=", mul)
'''



'''
# For Loop Example 5
for a in range (1,10,2):
    #break
    print(a)
    #break
'''


'''
# Using Break Example 1

for ch in "john.smith@pythoninstitute.org": 
    if ch == "@": 
        break 
    print(ch, end="")
'''


'''
# Using Break in While

while True:
    num=int(input("Enter a number: "))
    if num<0:
        break
    print("You entered: ", num)
'''


'''
# Using continue to not print the negative numbers 
for n in range (5):
    num=int(input("Enter a number: "))
    #if num<0:
     #   continue
    print(num)
'''


'''
# Difference between Break and Continue
# Use of break statement inside the loop

for val in "Birmingham":
    if val == "n":
        break
    print(val)
print("The end")


# Program to show the use of continue statement inside loops

for val in "Birmingham":
    if val == "n":
        continue
    print(val)

print("The end")
'''




'''
#Eat the vowels letters entered

user_word = input("Enter your word: ")
user_word = user_word.upper()

for letter in user_word:
    if letter == "A":
        continue
    elif letter == "E":
        continue
    elif letter == "I":
        continue
    elif letter == "O":
        continue
    elif letter == "U":
        continue
    else:
        print(letter)
'''


'''
# Printing Odd numbers Using For Loop
print("Printing Odd numbers Using For Loop")
for i in range(0, 11): 
    if i % 2 != 0: 
        print(i)
'''

'''
# Printing Odd numbers Using While Loop
print("Printing Odd numbers Using While Loop")
x = 1 
while x < 11: 
    if x % 2 != 0: 
        print(x) 
    x += 1
'''


'''
# Patterns

rows = int(input("Enter number of rows: "))

for a in range(rows):
    for b in range(a+1):
        print(" * ", end="")
    print("\n")
'''



'''
rows = int(input("Enter number of rows: "))

for i in range(rows, 0, -1):
    for j in range(0, i):
        print("* ", end=" ")
    print("\n")
'''



'''
# Pyramid with 2 stars
rows=int(input("Enter number of rows: "))
for i in range(rows):
    for j in range (rows-i-1):
        print(" ", end="")
    for j in range(i+1):
        print("*", end=" ")
    print()
'''


'''
# Pyramid with 3 stars
rows=int(input("Enter number of rows: "))
for i in range(rows):
    for j in range (rows-i-1):
        print(" ", end="")
    for j in range(2*i+1):
        print("*", end="")
    print()
'''



'''
# Pyramid with 3 stars another way
rows = int(input("Enter number of rows: "))

k = 0

for i in range(1, rows+1):
    for space in range(1, (rows-i)+1):
        print(end="  ")
   
    while k!=(2*i-1):
        print("* ", end="")
        k += 1
   
    k = 0
    print('')

'''


'''
#2.1

s = 0
for k in range(1, 10, 3):
    s = s + k
    print(s)



t=0
x=0
while x<10:
    x=x+3
    t=t+x
    print (t)
'''


'''
#2.2

for i in range(-10):
    print(i * i)

'''


'''
#2.3
total = 0
for number in range(9, 20):
    if number % 2 == 0 or number % 3 == 0:
        total = total + 1
        
print(total)

'''


'''
#3.1

n=int(input("Enter a number:"))
if n>1:
    for i in range(2,n//2):
        if(n%i)==0:
            print(n,"is not a prime number")
            break
    else:
        print(n,"is a prime number")
else:
    print(n,"is neither prime nor composite")
'''


'''
#5.1
sum = 0
for i in range(1, 101):
    sum = sum+(i*i)
    print("Sum of squares of", i, "= ", sum)
'''



'''
#5.2
rows = 5
columns = 6

# Loop through number of rows
for i in range(rows):
    
    # Loop through number of columns
    for j in range(columns):
        
        # Printing Pattern
        if(i == 0 or i == rows - 1 or j == 0 or j == columns - 1):
            print('*', end = '  ')
        else:
            print(' ', end = '  ')
    print()

'''



'''
#5.3

# Sum of Odd Numbers 

minimum = int(input(" Please Enter the Minimum Value : ")) 
maximum = int(input(" Please Enter the Maximum Value : "))
Oddtotal = 0

for number in range(minimum, maximum+1):
    if(number % 2 != 0):
        print(number)
        Oddtotal = Oddtotal + number

print("The Sum of Odd Numbers from {0} to {1} = {2}".format(minimum, maximum, Oddtotal))

'''



'''
# Lecture Investment Problem

# store the inputs
principal = float(input('Enter principal amount: '))
rate = float(input('Enter the interest rate: '))
time = float(input('Enter time (in years): '))
number = float(input('Enter the number of times that interest is compounded per year: '))

# convert rate
rate = rate/100

# calculate total amount
amount = principal * pow( 1+(rate/number), number*time)
# calculate compound interest
ci = amount - principal

# display result
print('Compound interest = %.2f' %ci)
print('Total amount = %.2f' %amount)
'''
