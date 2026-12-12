# Write a Python program that:
# 1. Creates two functions: task1() and task2().
# 2. task1() prints numbers from 1 to 5.
# 3. task2() prints "Hello Python" three times.
# 4. Creates two threads.
# 5. Starts both threads.
# 6. Uses join() for both threads.
# 7. Prints "All Tasks Completed" at the end.

import threading

def task1():
    for i in range(1,6):
        print(i)

def task2():
    for i in range(3):
        print("Hello Python")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()

print("All tasks are completed...")
