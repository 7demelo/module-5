#Exercise 1 — Sign of a Number
#Difficulty: Easy
#Concepts: if-elif-else
#Problem:
#Ask for an integer. Print Positive, Negative, or Zero.
#Example Input:
-3
#Expected Output:
#Negative
#Hint: Check > 0, then < 0, else zero.

#solution
number = int(input("please enter a number"))

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


#Exercise 2 — Even or Odd
#Difficulty: Easy
#Concepts: if-else, %
#Problem:
#Ask for an integer. Print Even or Odd.
#Example Input:
8
#Expected Output:
#Even
#Hint: number % 2 == 0.

#solution
number = int(input("please enter a number"))

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


#Exercise 3 — Age Category
#Difficulty: Easy
#Concepts: if-elif-else
#Problem:
#Ask for age. Print:
#Child if age < 12
#Teenager if 12 ≤ age ≤ 18
#Adult if age > 18
#Example Input:
15
#Expected Output:
#Teenager
#Hint: Use elif carefully so boundaries do not overlap wrongly.

#solution
age = int(input("please enter your age"))

if age < 12:
    print("Child")
elif age <= 18:
    print("Teenager")
else:
    print("Adult")


#Exercise 4 — for 1 to 10
#Difficulty: Easy
#Concepts: for, range
#Problem:
#Print numbers from 1 to 10, each on its own line, using a for loop.
#Example Input: (none)
#Expected Output:
1
2
...
10
#Hint: range(1, 11).

#solution
for number in range(1, 11):
    print(number)


#Exercise 5 — while Countdown
#Difficulty: Easy
#Concepts: while
#Problem:
#Using while, print numbers from 10 down to 1.
#Example Input: (none)
#Expected Output:
10
9
...
1
#Hint: Start i = 10, loop while i >= 1, then i -= 1.

#solution
i = 10

while i >= 1:
    print(i)
    i -= 1


