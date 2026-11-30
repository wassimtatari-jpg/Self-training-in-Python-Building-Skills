#import threading
import threading
#creat mision
def monitor_room(room,temperture):
    print(f"Room:{room},Temperture:{temperture}")
    print("_"*25)
#creat first thread in simple way
t1=threading.Thread(target=monitor_room,args=("kitchen",25))
t1.start()

#creat Second thread in simple way
t2=threading.Thread(target=monitor_room,args=("Bedroom",22))
t2.start()

#creat third thread in simple way
t3=threading.Thread(target=monitor_room,args=("office",19))
t3.start()

#waiting finsih progress
t1.join()
t2.join()
t3.join()