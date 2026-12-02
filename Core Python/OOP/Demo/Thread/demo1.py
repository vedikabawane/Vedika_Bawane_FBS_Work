from time import sleep
from threading import Thread
class Demo1(Thread):
    def run(self):
        for i in range(5):
            print("Samosa")
            sleep(1)

class Demo2(Thread):
    def run(self):
        for i in range(5):
            print("Kachori")
            sleep(1)

o1=Demo1()
o2=Demo2()
# o1.run()
# o2.run()
o1.start()
o2.start()
o1.join()
o2.join()
print("I am main thread")