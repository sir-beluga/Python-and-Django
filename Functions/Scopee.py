name='kushalpandey'#global variable name
def giveName(usern):
    name='Kushal'#local variable name
    return usern+name

print(giveName('Hello'))
print(name)


# LEGB 
# x='global'
# def outer():
#     x="enclosing"
#     def inner():
#         x='local'
#         print('inner ',x)
#     inner()
#     print('outer',x)
# outer()
# print("Global",x)


python='learn'
def this():
    python='Enclosed'
    def that():
        python='Local'
        print('local function',python)
    that()
    print("enclosed:",python)
this()
print("Global:",python)



