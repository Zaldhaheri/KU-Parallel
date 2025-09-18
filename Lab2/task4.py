import multiprocessing
import time

def sendName(queue):
    names = ["p1", "p2", "p3", "p4", "p5"]
    for name in names:
        queue.put(name)
        print(f"Parent sent: {name}")
        time.sleep(1)

def greet(queue):
    for _ in range(5):
        name = queue.get()
        print(f"Child received: Hello {name}")

if __name__ == "__main__":
    queue = multiprocessing.Queue()
    child = multiprocessing.Process(target=greet, args=(queue,))
    child.start()
    sendName(queue)
    child.join()