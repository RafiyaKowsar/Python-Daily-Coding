'''3. Check Prime Number
Write a Python program to check whether a given number is prime.
Test Case 1: Input: 29
Test Case 2: Input: 100'''

num = int(input("enter the number:"))

if num < 2:
    print(num, "is not a Prime Number")
else:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a Prime Number")
            break
    else:
        print(num, "is a Prime Number")

