# Writing the entire code in while loop:
# sum = 0
# for k in range(1, 10, 3):
# sum = sum + k
# print(sum)
#1, 4, 7
sum = 0
k = 1
while k < 10:
    sum += k
    k += 3
    print(k)