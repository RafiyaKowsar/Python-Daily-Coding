'''4. Print Prime Numbers in a Range
Write a Python program to print all prime numbers between two given numbers.
Test Case 1: Input: 10, 30
Test Case 2: Input: 1, 20
'''

start = int(input("enter the start number:"))
end = int(input("enter the end number:"))

for num in range(start,end+1):
    if num <2:
        continue
    for i in range(2,num):
        if num % i == 0:
            break
    else:
        print(num,end=" ")