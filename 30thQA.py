#1.create a function 2 addnum
#2.create a function to check even or odd
#3.create a function to get large number 

def addnum(num1, num2):
    return num1+num2

print(addnum(13,15))


def checkevenodd(num):
    if num%2==0:
        return "Even"
    else:
        return "Odd"

print(checkevenodd(int(input("enter a number :"))))


def returnLargeNum(num1,num2,num3):
    if num1>=num2 and num1>=num3:
        return num1
    elif num2>=num3 and num2>=num1:
            return num2
    else:
         return num3

print(returnLargeNum(50, 50, 10))
