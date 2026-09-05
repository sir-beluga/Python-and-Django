def newFunc(here):
    def inner(*args,**kwargs):
        return here(*args,**kwargs).upper()
    return inner

@newFunc
def another(name):
    return "Hi "+name

print(another(name="Kushal"))