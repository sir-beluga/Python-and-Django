# From a function's perspective:

# A parameter is the variable listed inside the parentheses in the function definition.

# An argument is the actual value that is sent to the function when it is called.

# example of function with one example 

# def myName(name): # name is a parameter 
#     print(name,"pandey")

# myName("Kushal")# kushal is an argument
# myName("Nikesh")
# myName('Unish')


def fullName(fname,lname):
    print(fname,lname)

fullName('kushal','Pandey')


def intro(name,college):
    print(f'my name is {name} and college is {college}')


intro('kushal','Softwarica')



# default parameters

print(" we use default parameter so that when the function is called without arguments it uses default value")


def country(name="Nepal"):
    print(f"hello my country name is {name}")


country()