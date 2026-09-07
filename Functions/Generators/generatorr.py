""""Generators are functions that can pause and resume their execution.
When a generator function is called, it returns a generator object, which is an iterator.
The code inside the function is not executed yet, it is only compiled. The function only 
executes when you iterate over the generator."""

def generator():
    yield "nigga"
    yield "ufff"
    yield "goddamn"

for i in generator():
    print(i)


""""The yield keyword is what makes a function a generator.
When yield is encountered, the function's state is saved,
and the value is returned. The next time the generator is 
called, it continues from where it left off."""


# def count(n):
#     if n<=0:
#         yield 0
#     else:
#         print(n)
#         yield from count(n-1)

# for i in count(10):
#     print(i)



def count_upto(n):
    count=1
    while count<=n:
        yield count
        count+=1

for i in count_upto(19):
    print(i)



def large_seq(n):
    for i in range(n):
        yield i


x=large_seq(100000)
print(next(x))
print(next(x))
print(next(x))

#You can manually iterate through a generator using the next() function:

def names():
    yield "nikesh"
    yield "unish"
    yield "Kushal"

new=names()
print(next(new))
print(next(new))
print(next(new))


list1=[x*x for x in range(5)]
print(list1)

gen_exp=(x*x for x in range(5))
print(gen_exp)
print(list(gen_exp))

# Calculate sum of squares without creating a list
sumof=sum(x*x for x in range(10))
print(sumof)

# Get first 100 Fibonacci numbers

def fibonacci():
    a,b=0,1
    while True:
        yield a
        a,b=b,a+b

gen=fibonacci()
for _ in range(100):
    print(next(gen))



