# using a loop
import time

start = time.time()
total = 0

for number in range(1, 1000000001):

    total = total + number

end = time.time()
print(total)
print(f"Time taken {round(end-start, 8)}")

    
