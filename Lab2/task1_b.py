import multiprocessing
import os

def child_process(name):
    print(f"Hello: parent pid={os.getppid()}, child pid={os.getpid()}")

if __name__ == "__main__":
    processes = []
    for i in range(3):
        p = multiprocessing.Process(target=child_process, args=(f"p{i + 1}",))
        processes.append(p)
        p.start()
    for p in processes:
        p.join()
    print(f"Parent process: pid={os.getpid()}, children={[p.pid for p in processes]}")