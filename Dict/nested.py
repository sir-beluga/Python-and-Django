family={
   "Kushal":{
        "address":"Bardiya",
        'age':20,
        'subject':'IT',
        'student':True
    },
    "Unish":{
        'address':'Jhapa',
        'age':20,
        'subject':'IT',
        'student':True
    },
   "nikesh":{
            'address':"Kathmandu",
            'age':19,
            'subject':'IT',
            'student':True
        }

}

studemts={

}

for i,obj in family.items():
    print(i)
    for j in obj:
        print(j,":",obj[j])


student1={
    'name':'prachanda',
    'class':'2nd year',
    'place':'kathmandu'
}
student2={
    'name':'Ganeshman',
    'class':'2nd year',
    'place':'nepalgunj'
}
student3={
    'name':'Oli',
    'class':'2nd year',
    'place':'bardiya'
}

namunas={
    "namuna 1":student1,
    "namuna 2":student2,
    "namuna 3":student3
}
print(namunas['namuna 1']['name'])

for i,j in namunas.items():
    print("==========================")
    print(i)
    for x in j:
        print(x,":",j[x])
