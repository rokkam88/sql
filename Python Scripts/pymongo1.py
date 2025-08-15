from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/") 

db = client['employees']
empcollection = db.employees
while True:
    eno = int(input("enter a number"))
    name = input("enter a name")
    Sal = int(input("enter a salary"))
    addr = input("enter the address")
    doc = {'ENO':eno,'two':name,'three':Sal,'four':addr}
    empcollection.insert_one(doc)
    print("document inserted successfully")
print("thank you using our application")   

    
    