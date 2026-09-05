def newFunc(x):
    def func(name):
        return x(name).lower()
    return func

@newFunc
def world(name):
    return "Hello "+name


print(world("kushal"))