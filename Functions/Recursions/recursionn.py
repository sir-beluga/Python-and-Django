# simple recursion example 
def countdown(n):
    if n<=0:
        print("errrrrr")
    else:
        print(n)
        countdown(n-1)

countdown(10)


# n * factorial(n - 1)

def factorial(n):
    if n==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)


print(factorial(3))

#fibonacci(n - 1) + fibonacci(n - 2)

def fibonacci(n):
    if n<=1:
        return n
    else:
        return fibonacci(n-1)+fibonacci(n-2)

print("fibonacci",fibonacci(9))