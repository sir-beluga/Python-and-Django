# 1. Positional Arguments
# Passed in order, matched by position.

def greet(name,age):
    print(f"hello {name} my age is {age}")

greet("alice",40)

# 2. Keyword Arguments
# Passed using name=value, order doesn't matter.
# You can mix positional and keyword arguments in a function call.
# However, positional arguments must come before keyword arguments:



def hello(name,age):
    print(f'hello {name} my age is {age}')

hello(age=20,name='kushal')


# 3. Default Arguments

# Give a parameter a fallback value if the caller doesn't provide one.

def default(name,age=20):
    print(f"hello {name} my age is {age}")

default("nikesh")


# 4. Positional-Only Parameters (/)
# Parameters before / must be passed positionally.

def divide(a,b,/):
    return a/b

x=divide(10,2)
print(x)

# 5. Keryword-Only Paameters (*)
# Parameters after * must be passed as keywords.

def connect(*,host,timeout):
    print(host,timeout)

connect(host='username',timeout="30s")