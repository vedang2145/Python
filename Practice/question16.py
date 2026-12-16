# Write a Python program to:
# 1. Create a function print_numbers() that prints numbers from 1 to 5.
# 2. Create another function print_messages() that prints "Learning Python" 3 times.
# 3. Create two threads for these functions.
# 4. Start both threads and use join() to wait for their completion.
# 5. Print "Program Completed" at the end.

import threading
import time

def print_numbers():
    for i in range(1,6):
        print(i)

def print_messages():
    for i in range(3):
        print("Learning Python")

t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_messages)

t1.start()
t2.start()

t1.join()
t2.join()

print("Program Completed...")