import threading

user_data=threading.local()

def process(user):
    user_data.user=user
    handel()
def handel():
    print(f"Data process {user_data.user}")

threads=[]
users=["wassim",'mohamed','sami']

for user in users:
    t=threading.Thread(target=process,args=(user,))
    threads.append(t)
    t.start()
for i in threads:
    t.join()



