import threading 
import time

def greet():
    time.sleep(3)
    print("Hello")

t1 = threading.Thread(target=greet)



t1.start()
t1.join()


