i=1
while i<6:
    print(i)
    i+=1


# break : to break the loop 


j=1
while j<6:
    print(j)
    if j==3:
        break
    j+=1



# continue: to skip the specific iteration of the loop 


i=1
while i<10:
    i+=1
    if i==5:
        continue
    print(i)