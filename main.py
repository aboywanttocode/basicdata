import time
start = time.time()
for i in range(1000):
    print("Iteration", i)
end = time.time()
print("Total time taken:", end - start)