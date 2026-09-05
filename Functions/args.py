# Arbitrary Arguments - *args
# If you do not know how many arguments will be passed into your function, add a * before the parameter name.
# , the function will receive a tuple of arguments and can access the items accordingly:

# def add(*numbers):
#     return sum(numbers)

# x=add(1,2,3,4,5,6,7,8,9)
# print(x)

# def child(*kids):
#     return kids[1]

# x=child('kushal','kinjal','xyz')
# print(f"{x} is second child")


# def sum(*args):
#     s=0
#     for i in args:
#         s+=i
#     return s

# result=sum(1,2,3,4,5,6)
# print(result)

# def myfunction(*args):
#     print("Type; ",type(args))
#     print("First argument:",args[0])
#     print("second argument:",args[1])
#     print("all arguments",args)

# myfunction("Emil", "Tobias", "Linus")



# def result(first,*rest):
#     second=max(rest)
#     return (first+second)/2

# here=result(10,4,5,6,15)
# print(here)


def ano(first,*marks):
    second=sum(marks)
    total=len(marks)+1
    return (first+second)/total

x=ano(1,2,3,4,6,7)
print(x)


# You can combine regular parameters with *args.

# Regular parameters must come before *args:

def welcome(greeting,*names):
    for name in names:
        print(greeting,name)


welcome('hello','kushal','Alex','john')


def number(*valuess):
    total=0
    for i in valuess:
        total+=i
    return total

print(number(1,2,3,4,5,6,7))


def my_function(*numbers):
    if len(numbers)==0:
        return None
    max_num=numbers[0]
    for i in numbers:
        if i>max_num:
            max_num=i
    return max_num

print(my_function(1,2,3,4,5,6))


def my(*inter):
    return max(inter)

print(my(1,2,3,4,5))



def greetName(greet,*name):
    for i in name:
        print(greet,i)

greetName('namaste','Kushal','nikesh','Unish')