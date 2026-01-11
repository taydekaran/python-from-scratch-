# Example 1: Factorial Calculation
def factorial(n):
    if n == 0:  # Base case
        return 1
    else:       # Recursive case
        return n * factorial(n - 1)

print(factorial(5))
# Example 2: Fibonacci Sequence
def fibonacci(n):
    if n <= 0:  # Base case
        return 0
    elif n == 1:  # Base case
        return 1
    else:  # Recursive case
        return fibonacci(n - 1) + fibonacci(n - 2)  
print(fibonacci(6))
# Example 3: Sum of Natural Numbers
def sum_natural_numbers(n):
    if n == 1:  # Base case
        return 1
    else:  # Recursive case
        return n + sum_natural_numbers(n - 1)
print(sum_natural_numbers(10))
# Example 4: Power Calculation
def power(base, exp):
    if exp == 0:  # Base case
        return 1
    else:  # Recursive case
        return base * power(base, exp - 1)
print(power(2, 3))  # 2^3 = 8
# Example 5: Greatest Common Divisor (GCD)
def gcd(a, b):
    if b == 0:  # Base case
        return a
    else:  # Recursive case
        return gcd(b, a % b)
print(gcd(12, 8))  # GCD of 12 and 8 is 4
# Example 6: Reverse a String
def reverse_string(s):
    if len(s) == 0:  # Base case
        return s
    else:  # Recursive case
        return s[-1] + reverse_string(s[:-1])
print(reverse_string("hello"))