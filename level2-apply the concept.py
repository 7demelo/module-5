#Exercise 6 — Divisible by 3 and 5
#Difficulty: Easy
#Concepts: if, and, %
#Problem:
#Ask for a number. Print Yes if divisible by both 3 and 5, else No.
#Example Input:
15
#Expected Output:
#Yes
#Hint: (n % 3 == 0) and (n % 5 == 0).

#solution
n = int(input())

if n % 3 == 0 and n % 5 == 0:
    print("Yes")
else:
    print("No")


#Exercise 7 — Marks Band
#Difficulty: Medium
#Concepts: if-elif-else
#Problem:
#Ask for marks. Print:
#Fail if < 40
#Pass if 40–60
#Good if 61–80
#Excellent if > 80
#Example Input:
75
#Expected Output:
#Good
#Hint: Order conditions from highest band or use careful ranges.

#solution
marks = int(input())

if marks < 40:
    print("Fail")
elif marks <= 60:
    print("Pass")
elif marks <= 80:
    print("Good")
else:
    print("Excellent")


#Exercise 8 — Sum 1 to 10
#Difficulty: Easy
#Concepts: for, accumulator
#Problem:
#Using a for loop, compute and print the sum of the first 10 natural numbers.
#Example Input: (none)
#Expected Output:
55
#Hint: total = 0, then total += i.

#solution
total = 0

for i in range(1, 11):
    total += i

print(total)


#Exercise 9 — Evens 1 to 50
#Difficulty: Easy
#Concepts: for, range step or if
#Problem:
#Print all even numbers from 1 to 50 (inclusive), one per line.
#Example Input: (none)
#Expected Output: (starts with)
2
4
6
#(ends with 50)
#Hint: range(2, 51, 2) is simplest.

#solution
for i in range(2, 51, 2):
    print(i)



#Exercise 10 — Reverse String with for
#Difficulty: Medium
#Concepts: for over string, accumulator string
#Problem:
#Ask for a string. Build its reverse using a for loop (do not use [::-1] for this exercise) and print it.
#Example Input:
#hello
#Expected Output:
#olleh
#Hint: Start rev = "", then rev = char + rev each time.

#solution
text = input()

rev = ""

for char in text:
    rev = char + rev

print(rev)