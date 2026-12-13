# Write a Python program that:
# 1. Imports threading and time.
# 2. Creates a function task1() that prints numbers from 1 to 5, with a 1-second pause after each number.
# 3. Creates a function task2() that prints "Learning Python" three times, with a 1-second pause after each print.
# 4. Creates two threads.
# 5. Starts both threads.
# 6. Uses join() for both threads.
# 7. Prints "All Tasks Completed" at the end.

import threading
import time

def task1():
    for i in range(1,6):
        print(i)
        time.sleep(1)

def task2():
    for i in range(3):
        print("Learning Python")
        time.sleep(1)

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()

print("All tasks completed...")

