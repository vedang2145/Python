# Write a Python program to:
# 1. Import threading and time modules.
# 2. Create two functions: numbers() and messages().
# 3. numbers() should print even numbers from 2 to 10.
# 4. Add a 1-second delay after each number using time.sleep(1).
# 5. messages() should print "Thread is Running..." four times.
# 6. Create and start two threads.
# 7. Use join() and print "All Tasks Completed" at the end.

import threading
import time

def numbers(self):
    for i in range(2,11):
        if i % 2 == 0:
            print(i)
        time.sleep(1)

def messages(self):
    for i in range(4):
        print("Thread is Running...")

t1 = threading.Thread(target=numbers)
t2 = threading.Thread(target=messages)

t1.start()
t2.start()

t1.join()
t2.join()

print("All tasks are completed...")