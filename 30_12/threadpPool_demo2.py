from concurrent.futures import ThreadPoolExecutor
import time

def func(sec):
    print(f"sleep for {sec} sec")
    time.sleep(sec)
    return sec

# def main():
#     st=time.perf_counter()
#     with ThreadPoolExecutor() as executor:
#         f1=executor.submit(func,3)
#         f2=executor.submit(func,5)
#         f3=executor.submit(func,1)
#         print(f3.result())
#         print(f1.result())
#         print(f2.result())
#     en = time.perf_counter()
#     return en-st

def main():
    st=time.perf_counter()
    with ThreadPoolExecutor(max_workers=5) as executor:
        l=[3,1,5]
        result=executor.map(func,l)
        for i in result:
            print(i)
    en = time.perf_counter()
    return en-st
print(main())