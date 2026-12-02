#basic code for decorators
def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

@my_decorator
def greet():
    print("Hello, World!")
greet()

print("--"*20)

#Functions are first class objects
def shout(text):
    return text.upper()

yell=shout
print(yell("hi"))

#Nested / inner functions 
def ouyter():
    def inner():
        return "inside inner function"
    return inner() ##calling the inner function


# remembers variables from the outer function 
#in real time easy example 
def outer_function(Login):
    def inner_function():
        if Login:
            return "Welcome User"
        else:
            return "Please login"
    return inner_function()

print(outer_function(True))
print(outer_function(False))

# another example of closure
def make_multiplier(n):
    def multiply(x):
        return x * n    ## n remembered from outer scope
    return multiply
 
double = make_multiplier(3)  ## 3 is remembered from outer scope
print(f"closures exaample : {double(5)}")        ## 15


 #handling arguments and return values in decorators
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Something is happening before the function is called.")
        result = func(*args, **kwargs)
        print("Something is happening after the function is called.")
        return result
    return wrapper  

@my_decorator
def greet(name):
    print(f"Hello, {name}!")
    return f"Greeted {name}"

out =greet(str(input("enter your name :")))
greeted_message = greet("Bob")
print(greeted_message)  # Output: Greeted Bob 