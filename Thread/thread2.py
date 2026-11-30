import threading

def hello(name):
    print(f"Hello {name}")

t=threading.Timer(3.0,hello,args=["wassim"])

t.start()