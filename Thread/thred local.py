import threading

data_local=threading.local()

def proces():
    data_local.value=threading.current_thread().name
    print(f"value in {threading.current_thread().name}:{data_local.value}")
theads=[]

for i in range(5):
    t=threading.Thread(target=proces)
    theads.append(t)
    t.start()
for t in theads:
    t.join()


