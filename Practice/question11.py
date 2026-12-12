# Write a Python program that:
# 1. Imports the time module.
# 2. Prints numbers from 1 to 5 using a loop.
# 3. Pauses for 2 second after printing each number using time.sleep(2).
# 4. Prints "Countdown Completed" at the end.

import time

for i in range(1,6):
    print(i)
    time.sleep(2)

print("Countdown Completed...")    