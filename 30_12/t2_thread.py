# import threading
# import pymongo
# from concurrent.futures import ThreadPoolExecutor
# dbs = pymongo.MongoClient("mongodb://localhost:27017/")
# db = dbs["ExampeThread"]
# coll = db["thread"]
#
#
# def insert(x,y):
#     coll.insert_many([{f"num{i}":i} for i in range(x,y)])
#
# def thread(r):
#     t_name=["T1","T2","T3","T4","T5"]
#     t=[]
#
#     for i in range(len(t_name)):
#         t_name[i]=threading.Thread(target=insert,args=r[i])
#         t.append(t_name[i])
#         t_name[i].start()
#         print(t_name[i],"working")
#     for i in t:
#         i.join()
#
#     print("done")
#
#
# r=[(1,20001),(20001,40001),(40001,60001),(60001,80001),(80001,100001)]
# thread(r)