# IF-ELSE

'''
if condition1:
    instruction1
elif contidion2:
    instruction2
else
    instruction3
'''

'''
result = "approved" if score >= 6 else "not approved"
'''


# WHILE

'''
while condition1:
    instructions
'''

# FOR

'''for i in range(3):
    print(i)
'''

'''for i, letra in enumerate("abc"):
    print(i, letra)
'''

# EXERCISES

# 1: Read an integer. if n < 0, print "negative" and end the program. Otherwise, print "zero" if n == 0,
# "positive even" if n is even and "positive odd" if n is odd.

'''n = int(input("Enter an integer: "))

if (n < 0):
    print("Negative")
elif (n == 0):
    print("Zero")
else:
    if (n % 2 == 0):
        print("Positive even")
    else:
        print("Positive odd")
'''

# 2: Read an integer n (it can be negative). Print the multiplication table of n from 1 to 10, line by line.

'''n = int(input("Enter any integer: "))

for i in range(1, 11):
    print(f"{n} X {i:2d} = {n*i:4d}")
'''

# 3: Read an integer n. If n < 0 print "invalid". If n == 0 or n == 1 print "1". Otherwise, calculate n!.

'''n = int(input("Enter an integer: "))

n_factorial = 1
print(n, end = '')
'''

# for loop

'''for i in range(n-1, 0, -1):
    print(" x", i, end = '')
    n_factorial *= i

print(" =", n_factorial * n)
'''

# while

'''while (n > 1):
    n_factorial *= n
    n -= 1
    print(" x", n, end = '')

print(" =", n_factorial)
'''

# 4: Read an integer (n >= 0). Print the n first numbers from Fibonacci sequence in one line.

'''n = int(input("Enter a positive integer: "))

f0 = 0
f1 = 1

print(f0, f1, end = '')

while n > 1:
    f3 = f1 + f0
    f0 = f1
    f1 = f3
    print(f" {f3}", end = '')
    n -= 1
'''

# 5: Read an integer n. If n < 2 print "n is not a prime number". Otherwise, use for with range(2, n) to verify
# if n is a prime number

'''n = int(input("Enter an integer: "))

if (n < 2):
    print(f"{n} is not a prime number")
else:
    for i in range(2, n):
        if (n % i == 0):
            print(f"{n} is not a prime number")
            break
    else:
        print(f"{n} is a prime number")
'''

# 6: Read numbers repeatedly until the user enters in 0. In the end, print how many numbers were given,
# their sum, their mean, the greatest and smallest value.

'''tot = 0
sum_numbers = 0
greatest = None
smallest = None

while True:
    n = int(input("Number: "))

    if n == 0:
        break

    tot += 1
    sum_numbers += n

    if (greatest is None or n > greatest):
        greatest = n

    if (smallest is None or n < smallest):
        smallest = n

if (tot == 0):
    print("No number was read")

else:
    print(f"Total of numbers = {tot}")
    print(f"Sum = {sum_numbers}")
    print(f"Mean = {sum_numbers/tot}")
    print(f"Greatest number = {greatest}")
    print(f"Smallest number = {smallest}")
'''

# 7: Read an integer n (n ≥ 1). Generate the Collatz sequence: if n is even,
# the next number is n // 2; if it is odd, the next number is 3 * n + 1. Continue until you reach 1.

'''n = int(input("Integer: "))

while n > 1:
    if (n % 2 == 0):
        n = n // 2
        print(f" {n}", end = '')
    else:
        n = 3*n + 1
        print(f" {n}", end = '')
'''
