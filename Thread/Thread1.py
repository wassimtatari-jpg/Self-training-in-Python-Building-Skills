import threading

class Mythread(threading.Thread):
    def run(self):
        print("Thread method start")

t=Mythread()
t.start()
t.join()