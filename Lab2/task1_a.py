import os

def child_process(name):
    print(f"{name}: Hello -: parent PID={os.getppid()}, child PID={os.getpid()}")

if __name__ == "__main__":
    children = []
    for i in range(3):
        pid = os.fork()
        if pid == 0:
            child_process(f"p{i + 1}")
            os._exit(0)
        else:
            children.append(pid)
    print(f"Parent process: pid={os.getpid()}, children={children}")