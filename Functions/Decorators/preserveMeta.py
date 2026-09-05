# here we can only return name of function
def func():
    return "Hello"

print(func.__name__)
print("====================================================")

import functools
def changeCase(name):
    @functools.wraps(name)
    def inner():
        return name().upper()
    return inner

@changeCase
def normie():
    return "Hello World"

print(normie())
print(normie.__name__)

""""
To fix this, Python has a built-in function called functools.wraps 
that can be used to 
preserve the original function's name and docstring.
"""