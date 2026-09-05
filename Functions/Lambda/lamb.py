# lambda arguments : expression


# a=lambda x:x+1
# print(a(2))


# b= lambda a,b:a*b
# print(b(2,3))

# c= lambda x,y,z:x+y*z
# print(c(1,2,3))


def myFn(no):
    return lambda a:a*no

hello=myFn(10)
print(hello(2))



def entire(bas):
    return lambda n:n*bas

nice=entire(2)
print(nice(2))