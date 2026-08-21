'''2. Check Palindrome Number
Write a Python program to check whether a given number is a palindrome.
Test Case 1: Input: 121
Test Case 2: Input: 1234
'''

num = int(input("enter the number"))
temp = num
rev = 0
while temp>0:
    digit = temp % 10
    rev = rev*10+digit 
    temp = temp//10

if num == rev:
    print(num,"Palindrome number")
else:
    print(num,"Not a Palindrome number")