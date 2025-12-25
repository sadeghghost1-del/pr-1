from itertools import cycle
import time

a = cycle(["-" , "/" , "|" , "\\" ])


for i in range (20):
    print("\r" , next(a) ,end="")
    time.sleep(0.2)

