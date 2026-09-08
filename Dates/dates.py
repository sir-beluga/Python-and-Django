import datetime
x=datetime.datetime.now()
print(x)



n=datetime.datetime.now()
print(n.year)
print(n.strftime("%A"))
print(n.strftime("%B"))
print(n.strftime("%C"))
print(n.strftime("%D"))

"""Creating Date Objects
To create a date, we can use the datetime() class (constructor) of the datetime module.
The datetime() class requires three parameters to create a date: year, month, day."""

y=datetime.datetime(2020,5,11)
print(y)

"""The datetime() class also takes parameters for time and timezone
(hour, minute, second, microsecond, tzone),
but they are optional, and has a default value of 0, (None for timezone)."""





"""The strftime() Method
The datetime object has a method for formatting date objects 
into readable strings. The method is called strftime(), and takes one
 parameter, format, to specify the format of the returned string:"""
a=datetime.datetime(2025,6,25)
print(a.strftime("%B"))
print(a.now())



