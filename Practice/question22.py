# Write a Python program to:
# 1. Import the threading module.
# 2. Create two functions: task1() and task2().
# 3. task1() should print numbers from 1 to 5.
# 4. task2() should print "Learning Python" five times.
# 5. Create two threads and start both threads.
# 6. Use join() to wait for both threads to finish.
# 7. Print "Execution Completed" at the end.

import threading

def task1():
    for i in range(1,6):
        print(i)

def task2():
    for i in range(5):
        print("Learning Python")

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()

print("Execution Completed...")