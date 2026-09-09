x=None
print(type(x))

"""
None type specifies the absense of value on  python.
"""

# comparing to none
marks=None
if marks is None:
    print("no value yet.............pending")
else:
    print(f"hello student your marks on OOP subject is {marks}")


passed=None
if passed is not None:
    print("you passed on all subs")
else:
    print("sadly you failed")



def myfunc():
    n=5

print(myfunc())