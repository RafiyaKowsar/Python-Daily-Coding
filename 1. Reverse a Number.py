'''Write a Python program to reverse the digits of a given integer.
Test Case 1: Input: 12345
Test Case 2: Input: 9080'''

num = int(input())
rev = 0
while num>0:
    digit = num % 10
    rev = rev*10+digit 
    num = num//10

print("Reverse number is:",rev)

# 2. Check Palindrome Number
# Write a Python program to check whether a given number is a palindrome.
# Test Case 1: Input: 121
# Test Case 2: Input: 1234