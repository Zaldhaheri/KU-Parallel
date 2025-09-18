import random
import time
from multiprocessing import Pool, cpu_count

def is_in_circle(_):
    x = random.uniform(-1, 1)
    y = random.uniform(-1, 1)
    return 1 if x**2 + y**2 <= 1 else 0

def estimate_pi_sequential(N):
    count = 0
    for _ in range(N):
        count += is_in_circle(None)
    return 4 * count / N

def estimate_pi_parallel(N):
    with Pool(cpu_count()) as pool:
        results = pool.map(is_in_circle, [None]*N)
    return 4 * sum(results) / N

if __name__ == "__main__":
    N = 1000000  # Number of trials

    start_seq = time.time()
    pi_seq = estimate_pi_sequential(N)
    end_seq = time.time()

    start_par = time.time()
    pi_par = estimate_pi_parallel(N)
    end_par = time.time()

    print(f"Sequential π estimate: {pi_seq}")
    print(f"Parallel π estimate:   {pi_par}")
    print(f"Sequential time: {end_seq - start_seq:.4f} seconds")
    print(f"Parallel time:   {end_par - start_par:.4f} seconds")
    speedup = (end_seq - start_seq) / (end_par - start_par)
    print(f"Speedup: {speedup:.2f}x")