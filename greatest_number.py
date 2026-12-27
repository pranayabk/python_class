a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))
if a > b and a > c:
    print("The greatest number is a:", a)
elif b > a and b > c:
    print("The greatest number is b:", b)
elif c >a  and c >b:
    print("The greatest number is c:", c)
elif a=b and c > b:
    print("The greatest number is c", c)
elif c=b and a > b:
    print("The greatest number is a", a)
else :
    print("All numbers are equal")
    
