from threading import Thread
from time import sleep
def fun1():
    for i in range(4):
        print("I am fun1")
        sleep(1)

def fun2():
    for i in range(4):
        print("I am fun2")
        sleep(1)

o1=Thread(target=fun1)
o2=Thread(target=fun2)
o1.start()
o2.start()
