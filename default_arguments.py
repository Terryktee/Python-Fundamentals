def net_price(list_price,discount = 0,tax=0.05):
    return list_price * (1-discount) * ( 1 + tax)

print(net_price(500,0.1))
print(net_price(500,0.1,0))


#count_up_time
import time

def count(end,start=0):
    for x in range(start,end+1):
        print(x)
        time.sleep(1)
count(0,10)

#Arbitrary functions

def add(*args):
    total=0
    for arg in args:
        total +=arg
    return total
print(add(5,2))