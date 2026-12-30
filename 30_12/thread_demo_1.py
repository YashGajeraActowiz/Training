# import threading
# import time
#
# def func(sec):
#     print(f"sleep for {sec} sec")
#     time.sleep(sec)
#
# def main():
#     st=time.perf_counter()
#
#     t1=threading.Thread(target=func,args=[3])
#     t2=threading.Thread(target=func,args=[1])
#     t3=threading.Thread(target=func,args=[5])
#     t1.start()
#     t2.start()
#     t3.start()
#     t1.join()
#     t2.join()
#     t3.join()
#
#     en = time.perf_counter()
#     return en-st
# print(main())