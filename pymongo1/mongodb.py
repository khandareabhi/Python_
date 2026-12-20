
import pymongo

client=pymongo.MongoClient("mongodb://127.0.0.1:27017/")

db=client['College1']

col=db['Student1']

col.insert_one({"name":"abc","roll_no":23})

col.insert_one({"name":"abcd","roll_no":26})

print("inserted record")

for i in col.find():
    print(i)

col.update_one({"name":"abcd"},{"$set":{"roll_no":29}})

print("updated")

record=col.find({"name":"abc"})

for i in record:
    print(i)

print("find successful")
