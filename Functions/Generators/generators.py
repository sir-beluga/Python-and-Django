""""Generator Methods
Generators have special
 methods for advanced control:"""


"""The send() method allows you to send a value to the generator:"""
def echo_generator():
    while True:
        received=yield
        print("Received: ",received)

gen=echo_generator()
next(gen)
gen.send('hello')
gen.send('world')
gen.send("what's up my niga")

"""The close() method stops the generator:"""

def mygen():
    try:
        yield 1
        yield 2 
        yield 3
    finally:
        print('closed')

gen1=mygen()
print(next(gen1))
print(next(gen1))
print(next(gen1))
gen.close()

""""""