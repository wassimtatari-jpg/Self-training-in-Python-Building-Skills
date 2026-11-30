import threading

local_data=threading.local()
def monitor_room(room,temperture):    
    local_data.room=room
    local_data.temperture=temperture
    report_status()
def report_status():
    print(f"Room: {local_data.room}, Temperture: {local_data.temperture}")
    print("_"*25)
def system_alert():
    print('System Alert:Temprature monitor complete')

time=threading.Timer(5.0,system_alert)
time.start()
time.join()

thread1=threading.Thread(target=monitor_room,args=("kitchen",25))
thread1.start()
thread1.join()
thread2=threading.Thread(target=monitor_room,args=("office",18))
thread2.start()
thread2.join()
thread3=threading.Thread(target=monitor_room,args=('bedroom',22))
thread3.start()
thread3.join()


    
    

