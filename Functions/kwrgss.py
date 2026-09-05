# Arbitrary Keyword Arguments - **kwargs
# If you do not know how many keyword arguments will be passed into your function, add two asterisks ** before the parameter name.

# This way, the function will receive a dictionary of arguments and can access the items accordingly:
print("=================================")

def myFunc(**kid):
    print(f"his last name is",kid['lname'])

myFunc(fname='Tobias',lname='anthony',mname='prasad')

print("=================================")

def myVar(**vars):
    print("Name:",vars['name'])
    print("Age:",vars['age'])
    print("place:",vars["place"])
    print('All items',vars)

myVar(name='kushal',age=20,place='anamnagar')

print("=================================")
# Using **kwargs with Regular Arguments
# You can combine regular parameters with **kwargs
# Regular parameters must come before **kwargs

def intro(username,**details):
    print('Username',username)
    print('Additional Details:')
    for key,values in details.items():
        print(key,":",values)

intro('sir__beluga',name='Kushal',place='Bardiya',age=20,college='Softwarica')

print("=================================")

print("Combining *args and *kwrgs")



def combine(admin,*numbers,**users):
    print("Admin is :",admin)
    print("positional args sum:",sum(numbers))
    for key,values in users.items():
        print(key,":",values)


combine('sir__beluga',1,2,3,4,5,6,name='kushal',name1='nikesh',name2='Unish')