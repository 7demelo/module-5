#Exercise 11 — break at 6
#Difficulty: Easy
#Concepts: for, break
#Problem:
#Print numbers from 1 to 10, but stop completely when the number is 6 (6 should not print).
#Example Input: (none)
#Expected Output:
1
2
3
4
5
#Hint: if i == 6: break before printing, or print then break carefully — match expected output (1–5 only).

#solution
for i in range(1, 11):
    if i == 6:
        break
    print(i)



#Exercise 12 — continue Multiples of 3
#Difficulty: Easy
#Concepts: for, continue
#Problem:
#Print 1 to 10 but skip multiples of 3.
#Example Input: (none)
#Expected Output:
1
2
4
5
7
8
10
#Hint: if i % 3 == 0: continue.

#solution
for i in range(1, 11):
    if i % 3 == 0:
        continue
    print(i)



#Exercise 13 — Sentinel while
#Difficulty: Medium
#Concepts: while, break, input
#Problem:
#Keep asking the user for a number. Print each number. Stop when the user enters a negative number (do not print the negative).
#Example Input:
4
9
-1
#Expected Output:
4
9
#Hint: while True: + if number < 0: break.

#solution
while True:
    number = int(input())

    if number < 0:
        break

    print(number)


#Exercise 14 — pass Placeholder
#Difficulty: Easy
#Concepts: for, pass
#Problem:
#Write a for loop that runs 5 times with only pass in the body. Then print Loop finished.
#Example Input: (none)
#Expected Output:
#Loop finished
#Hint: Body can be only pass.

#solution
for i in range(5):
    pass

print("Loop finished")


#Exercise 15 — Factorial
#Difficulty: Medium
#Concepts: for, accumulator product
#Problem:
#Ask for a non-negative integer n. Print n! (factorial). Assume 0! = 1.
#Example Input:
5
#Expected Output:
120
#Hint: result = 1; multiply by each value in range(1, n + 1).

#solution
n = int(input())

result = 1

for i in range(1, n + 1):
    result *= i

print(result)


#Exercise 16 — Vowel Counter
#Difficulty: Medium
#Concepts: for, if, strings, membership
#Problem:
#Ask for a string. Count vowels a e i o u (case-insensitive) and print the count.
#Example Input:
#Education
#Expected Output:
5
#Hint: Loop text.lower(); if char in "aeiou".

#solution
text = input().lower()

count = 0

for char in text:
    if char in "aeiou":
        count += 1

print(count)
