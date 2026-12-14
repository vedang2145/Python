# Write a Python program that:
# 1. Imports threading and time.
# 2. Creates a function numbers() that prints even numbers from 2 to 10, with a 1-second pause after each number.
# 3. Creates a function messages() that prints "Thread is running" four times.
# 4. Creates two threads using these functions.
# 5. Starts both threads.
# 6. Uses join() so the main program waits for both threads.
# 7. Prints "Execution Completed" at the end.

import threading
import time

def numbers():
    for i in range(2,11):
        if i % 2 == 0:
            print(i)
        time.sleep(1)

def messages():
    for i in range(4):
        print("Thread is Running...")

t1 = threading.Thread(target=numbers())
t2 = threading.Thread(target=messages())

t1.start()
t2.start()

t1.join()
t2.join()

print("Execution Completed...")

