#wap remove dup from list .
#wa fun , accept a string and check string is pali or not .
#create decorator calculate n execute before return function . 


def Removedup(lst):
    return list(set(lst))

print(Removedup(list(input("Enter the list elements separated by space: ").split())))

def is_pali(s):
    if(type(s) != str):
        return "Input is not a string"
    else:
        s = s.lower().replace(" ", "")
        return s == s[::-1]

print(is_pali(12))
print(is_pali("MOM"))

#crete decorator which execute before return function 
def getmultiple_value(func):
    def wrapper(*args, **kwargs):
        print("enter to wrapper function")
        result = func(*args, **kwargs)
        print("multiplication complete.")
        return result
    return wrapper

print(getmultiple_value(lambda x, y: x * y)(5, 10))  # Example usage of the decorator








