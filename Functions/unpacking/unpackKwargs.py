def names(username,email):
    return username,email

login=dict(username='sir__beluga',email='beluga243@gmail.com')
output=names(**login)
print(output)


def student(std_name,std_ID,**kwargs):
    print("extra stuffs",kwargs)
    return std_name,std_ID


details={"std_name":"Kaushal Pandey","std_ID":250455,'age':20}
result=student(**details)
print(result)