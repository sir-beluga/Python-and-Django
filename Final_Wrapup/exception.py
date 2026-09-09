"""
The try block lets you test a block of code for errors.
The except block lets you handle the error.
The else block lets you execute code when there is no error.
The finally block lets you execute code, regardless of the result of the try- and except blocks.
"""

try:
    print(x)
except:
    print("X is not defined. Errrr")

print("=========================================================")

try:
    print(y)
#Print one message if the try block raises a NameError and another for other errors:
except NameError:
    print("variable X is not defined")
#You can define as many exception blocks as you want, 
#e.g. if you want to execute a special block of code for a special kind of error:
except:
    print("something went wrong")


print("=========================================================")

# we can add else block so that it runs when no errors are raised

try:
    print("hello world")
except:
    print("something went wrong")
else:
    print("else block")
print("=========================================================")

"""
Finally keyword : it runs no matter the code catches the error or not
"""

try:
    print(x)
except:
    print("something is out of value")
finally:
    print("code did not crashed")

print("=========================================================")

