def unpack(a,b,c):
    return a+b+c

number=['hello ','world', ' kushal']
value=unpack(*number)
print(value)


def make(n,o,p):
    return n,o,p

inters=[1,2,3]
result=make(*inters)
print(result)