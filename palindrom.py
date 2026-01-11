num = int(input("Enter a number: "))
numrevresce = int(str(num)[::-1])
if num == numrevresce:
    print("The number is a palindrome.")# Check if a number is a palindrome
else:
    print("The number is not a palindrome.")