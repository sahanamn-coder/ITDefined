#Create a function to calculate factorial of a number.
#Create a function to check whether a number is prime.
#Create a function with default arguments to calculate simple interest.
#Create a function that accepts multiple arguments using *args and returns their sum.
#Create a function that accepts keyword arguments using **kwargs and displays student details.
#Create a function that returns multiple values: sum, subtraction, multiplication, and division.
#Create a function to check whether a string is a palindrome.
#Create a recursive function to calculate factorial.

#1.Approach1
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n-1)       

out = factorial(int(input("enter a number :")))
print(out)

##1.Approach2
def print_factorial(n):
    # Create a list of numbers from n down to 1 as strings
    terms = [str(i) for i in range(n, 0, -1)]
    print(type(terms))
    print(terms)
    # Calculate the total
    result = 1
    for i in range(1, n + 1):
        result *= i
    # Join with 'x' and print
    print(f"{'x'.join(terms)} = {result}")

print_factorial(4) 
# Output: 4x3x2x1 = 24


#Create a function to check whether a number is prime.

def is_primenum(n):
    if n <=1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

prime = is_primenum(int(input("enter a number :")))
print(prime)