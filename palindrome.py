
num = int(input("Enter number: "))
p = num
palindrome = 0

while num > 0:
    d = num % 10
    palindrome = palindrome * 10 + d
    num = num // 10

if p == palindrome:
    print("Number is palindrome")
else:
    print("Number is not a palindrome")
