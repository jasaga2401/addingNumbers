# using an equation
import time
start = time.time()

n = 1000000001
total = n * (n + 1) // 2

end = time.time()
print(total)
print(f"Time taken {round(end-start, 8)}")
