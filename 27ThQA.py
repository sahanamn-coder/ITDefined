#write a programm to count even and odd number digits in a number
number = [1,2,3,4,5,6,7]
even=0
odd=0
for num in number:
    if(num%2==0):
        even+=1
    else:
        odd+=1
print(f"all odd numbers {odd}")
print(f"all even numbers {even}")

# Smallest and largest digit in a number
print(min(6,7,8))
print(max(6,7,8))

print(f"__"*20)

def smallest_digit(num):        
        smallest = 9
        for digit in str(num):
            if int(digit) < smallest:
                smallest = int(digit)
                return smallest

print(smallest_digit(678))

numbers = [17,33,56,81]
print(max(numbers))
#with for loop
largest = numbers[0]
smallest=number[0]
for num in numbers:
    if num > largest:
        largest = num
print(f"The largest number is {largest}")

#take 1 number multiplication of each digit - if number 123 . =6 

input=int(input("Enter a number: "))
multiple=1
for digit in str(input): 
     if(digit>0):
          multiple *=int(digit)
print(multiple)

 
 




    