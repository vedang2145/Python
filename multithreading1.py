# Create two functions:
# 1. task1() prints numbers from 1 to 5.
# 2. task2() prints "Hello Python" five times.
# 3. Create two threads using threading.Thread().
# 4. Start both threads.

import threading

def task1():
    for i in range(1,6):
        print(i,end=" ")

def task2():
    for i in range(5):
        print("Hello Python...")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()