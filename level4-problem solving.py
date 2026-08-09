#Exercise 17 — Multiplication Table
#Difficulty: Medium
#Concepts: for, f-strings
#Problem:
#Ask for an integer n. Print its multiplication table from 1 to 10 as n x i = product.
#Example Input:
5
#Expected Output:
# 5 x 1 = 5
# 5 x 2 = 10
...
# 5 x 10 = 50
#Hint: for i in range(1, 11):.

#solution
n = int(input("please enter a number"))

for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")


#Exercise 18 — Prime Check
#Difficulty: Challenging
#Concepts: for, if, break/flag
#Problem:
#Ask for an integer n > 1. Print Prime or Not prime.
#Example Input:
7
#Expected Output:
#Prime
#Hint: Check divisibility from 2 to n-1 (or to n//2). If any divides evenly → not prime.

#solution
n = int(input())

is_prime = True

for i in range(2, n):
    if n % i == 0:
        is_prime = False
        break

if is_prime:
    print("Prime")
else:
    print("Not prime")



#Exercise 19 — Fibonacci (10 terms)
#Difficulty: Challenging
#Concepts: for, variables swap/update
#Problem:
#Print the first 10 Fibonacci numbers starting with 0 and 1, separated-separated on one line:
# 0 1 1 2 3 5 8 13 21 34
#Example Input: (none)
#Expected Output:
# 0 1 1 2 3 5 8 13 21 34
#Hint: Keep a, b = 0, 1; each step print a, then a, b = b, a + b.

#solution
a, b = 0, 1

for i in range(10):
    print(a, end=" ")
    a, b = b, a + b


#Exercise 20 — Star Pyramid
#Difficulty: Challenging
#Concepts: nested loops or string *
#Problem:
#Ask for height h. Print a left-aligned pyramid of * with h rows.
#Example Input:
4
#Expected Output:
# *
# **
# ***
# ****
# Hint: print("*" * i) or nested loops.

#solution
h = int(input())

for i in range(1, h + 1):
    print("*" * i)
    