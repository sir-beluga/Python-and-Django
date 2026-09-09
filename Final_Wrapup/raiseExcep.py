age=20
if not type(age) is int:
    raise Exception("Only integer are allowed in age")
else:
    print(f"son you are {age} years old")



name="Aizen"
if not type(name) is str:
    raise Exception("Sorry name cannot be in other than string data type")
else:
    print(f'hello I am {name}. welcome to my soul society')