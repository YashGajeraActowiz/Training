import threading
import pymongo
from concurrent.futures import ThreadPoolExecutor
dbs = pymongo.MongoClient("mongodb://localhost:27017/")
db = dbs["ExampeThread"]
coll = db["threadPoll"]

def insert(x,y):
    coll.insert_many([{f"num{i}":i} for i in range(x,y)])
    print(x,"to",y,"data inserted")

def threadPoll(r):
    x = [x for x, y in r]
    y = [b for a, b in r]
    with ThreadPoolExecutor(max_workers=10) as executor:
        executor.map(insert,x ,y)

r=[(1,20001),(20001,40001),(40001,60001),(60001,80001),(80001,100001)]
threadPoll(r)