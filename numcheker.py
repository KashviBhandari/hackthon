# number analysis program that checks whether a number is prime, even or odd, and palindrome
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def is_palindrome(n):
    return str(n) == str(n)[::-1]

num = int(input("Enter a number: "))

# Even or Odd
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")

# Prime check
if is_prime(num):
    print("Prime number")
else:
    print("Not a prime number")

# Palindrome check
if is_palindrome(num):
    print("Palindrome number")
else:
    print("Not a palindrome")