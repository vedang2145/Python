import threading

def task1():
    print("Task 1 is Running...")

def task2():
    print("Task 2 is Running...")  

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()