import modules
modules.greeting("Kushal")
modules.greeting("Nikesh")
modules.greeting('Kushal')

modules.add(3,4)

x=modules.new_person['name']
print(x)

import modules as mx

mx.greeting('Alpha')
n=mx.new_person['age']
print(n)


"""Built-in Modules
There are several built-in modules in Python,
 which you can import whenever you like."""

import platform as nx

x=nx.system()
print(x)

# using the dir() function
"""List all the defined names belonging to the platform module:"""

y=dir(nx)
print(y)