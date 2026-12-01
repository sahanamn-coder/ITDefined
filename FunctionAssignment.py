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


#Create a function with default arguments to calculate simple interest.
def getSimpleIntrest(principal, rate=5, time=1):
    return (principal * rate * time) / 100

out = getSimpleIntrest(1000, 10, 2)
print(f"Simple Interest: {out}")
out1 = getSimpleIntrest(2000)
print(f"Simple Interest: {out1}")



#Create a function that accepts multiple arguments using *args and returns their sum.

def sum_multiple(*args):
    return sum(args)

result = sum_multiple(1, 2, 3, 4, 5)
print(f"Sum: {result}")



#Create a function that accepts keyword arguments using **kwargs and displays student details.
def display_student_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

display_student_details(name="Alice", age=20, grade="A")


#Create a function that returns multiple values: sum, subtraction, multiplication, and division.
def calculate_operations(num1, num2):
    sum_result = num1 + num2
    subtraction_result = num1 - num2
    multiplication_result = num1 * num2
    division_result = num1 / num2 if num2 != 0 else None
    return sum_result, subtraction_result, multiplication_result, division_result

print(calculate_operations(10, 5))


#Create a function to check whether a string is a palindrome.
def is_palindrome(s):
    return s == s[::-1]

print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False    

#using for loop 
def is_palindrome_loop(s):
    length = len(s)
    for i in range(length // 2):
        if s[i] != s[length - 1 - i]:
            return False
    return True     

print(is_palindrome_loop("mom"))  # True
print(is_palindrome_loop("car"))    # False



#Create a recursive function to calculate factorial.
def recursive_factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * recursive_factorial(n - 1)

print(recursive_factorial(5))  
