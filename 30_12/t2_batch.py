import pymongo
dbs = pymongo.MongoClient("mongodb://localhost:27017/")
db = dbs["ExampeThread"]
coll = db["batch"]

def insert(batch):
    # coll.update_many({},batch,)
    coll.insert_many(batch)


def batchMain():
    batch_size=1000
    batch=[]
    n=1
    while n<100001:
        if len(batch)<batch_size:
            batch.append({f"num{n}":n})
            n+=1
        else:
            insert(batch)
            print(n,"data inserted")
            batch=[]
    if len(batch)!=0:
        insert(batch)
# batchMain()