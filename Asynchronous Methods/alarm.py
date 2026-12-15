import asyncio

def show_message():
    print("alarm system started")
def first_alarm():
    print("First alarm")
    loop.stop()
def meeting_reminder():
    print("Meeting reminder")
loop=asyncio.new_event_loop()
asyncio.set_event_loop(loop)
when=loop.time()+3
loop.call_soon(show_message),loop.call_later(5,first_alarm),loop.call_at(when,meeting_reminder)

loop.run_forever()









