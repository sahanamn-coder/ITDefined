#decorators / Function inside a function
#Passing Parameters to another function
def add(d1,d2):
    return d1+d2


def Getvehicledistance(dist1,dist2):
    totaldist=add(dist1,dist2)
    return totaldist

print(Getvehicledistance(15,28))    


def outerfun():
    print("This is 1st function")
    def innerfun():
        print("This is 1st inner function inside main function")
    innerfun()
   
 
print(outerfun())
output=outerfun()

#function in function code 
def cart(item,price):
    def totalprice():
        return price*item
    return totalprice()

print(cart(5,10))