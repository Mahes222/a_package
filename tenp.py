# from multiprocessing import Process, Pipe
# import os

# def child_incrementer(conn):
#     try:
#         initial_number = conn.recv()
#         incremented_number = initial_number + 10 
#         conn.send(incremented_number)
        
#     except Exception:
#         pass
#     finally:
#         conn.close()


# if __name__ == "__main__":
#     parent_conn, child_conn = Pipe()
#     initial_value = 42 

#     p = Process(target=child_incrementer, args=(child_conn,))
#     p.start()

#     parent_conn.send(initial_value)
#     final_result = parent_conn.recv()

#     p.join()
#     parent_conn.close()




# from threading import Thread
# import queue
# q = queue.Queue()

# def child():
#     q.put("hi parent, it's the child")

# if __name__ == "__main__":
#     p = Thread(target=child)
#     p.start()
#     print(q.get())
#     q.task_done()
#     p.join()




# from multiprocessing import Process, Value

# def add_one(n):
#     n.value += 1
#     print(n.value)

# if __name__ == "__main__":
#     num = Value('i', 5)  # shared integer
#     p = Process(target=add_one, args=(num,))
#     p.start()
#     p.join()
#     print(num.value)


# import socket
# import multiprocessing
# import time

# def server():
#     s = socket.socket()
#     s.bind(("localhost", 5000))
#     s.listen(1)
#     conn, addr = s.accept()
#     data = conn.recv(1024).decode()
#     print("Server got:", data)
#     conn.send(b"hello from server")
#     conn.close()
#     s.close()

# def client():
#     c = socket.socket()
#     c.connect(("localhost", 5000))
#     c.send(b"hello from client i am maheswaran fom trichy")
#     print("Client got:", c.recv(1024).decode())
#     c.close()

# if __name__ == "__main__":
#     s = multiprocessing.Process(target=server)
#     s.start()

#     time.sleep(0.5)  # let server start up
#     client()
#     s.join()




# import threading

# class Monitor:
#     def __init__(self):
#         self.value = 0
#         self.condition = threading.Condition()

#     def increase(self):
#         with self.condition:
#             self.value += 1
#             print("Value:", self.value)
#             self.condition.notify_all()

# monitor = Monitor()

# def worker():
#     for _ in range(3):
#         monitor.increase()

# threads = [threading.Thread(target=worker) for _ in range(2)]
# for t in threads: t.start()
# for t in threads: t.join()



# with open("pythonlib", "rb") as f:
#     f.seek(100)  # jump to byte 100
#     data = f.read(200)  # read next 20 bytes
#     print(data)







import argparse

parser = argparse.ArgumentParser(prog="greeter", description="Say hi to someone.")
parser.add_argument("name", help="Name of the person to greet")                # positional
parser.add_argument("-t", "-times", type=int, default=1, help="How many times to print the greeting")
parser.add_argument("-v", "--verbose", action="store_true", help="Verbose mode")

args = parser.parse_args()   # from CLI; in tests you can use parse_args(['Alice','-t','3'])
for _ in range(args.times):
    print(f"Hi {args.name}!")
if args.verbose:
    print("Verbose: greeting completed.")
