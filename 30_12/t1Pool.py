from concurrent.futures import ThreadPoolExecutor
import time

n = [(1,1), (1,2), (1,3), (1,4), (1,1), (1,2), (1,3), (1,4),
    (1,1), (1,2), (1,3), (1,4), (1,1), (1,2), (1,3), (1,4)]


def main():
    output = []
    def num(x, y):
        # print(x)
        sum = x + y
        output.append(sum)
    x=[x for x,y in n]
    y=[b for a,b in n]
    with ThreadPoolExecutor(max_workers=3) as executor:
        executor.map(num,x,y)
    return output
all_data=[]
# import json
for i in range(5000):
    data=main()
    if data not in all_data:
        all_data.append(main())

# print(all_data)
