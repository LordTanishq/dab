import socket
import threading
import time
import uuid

key_store, lock = {}, threading.Lock()

def manage_key(action, key=None):
    with lock:
        now = time.time()
        if action == "create":
            k = str(uuid.uuid4())
            key_store[k] = {"status": "available", "expiry": now + 300, "blocked_since": None}
            return k
        if action == "get":
            for k, v in key_store.items():
                if v["status"] == "available" and v["expiry"] > now:
                    v.update({"status": "blocked", "blocked_since": now})
                    return k
        if action == "unblock" and key in key_store and key_store[key]["status"] == "blocked":
            key_store[key].update({"status": "available", "blocked_since": None})
            return True
        if action == "keep_alive" and key in key_store and key_store[key]["expiry"] > now:
            key_store[key]["expiry"] = now + 300
            return True

def cleanup():
    while True:
        with lock:
            now = time.time()
            key_store.update({k: v for k, v in key_store.items() if v["expiry"] > now})
            for k, v in key_store.items():
                if v["status"] == "blocked" and now - (v["blocked_since"] or 0) >= 60:
                    v.update({"status": "available", "blocked_since": None})
        time.sleep(5)

def handle_client(conn):
    cmds = {
        "CREATE": lambda: f"CREATED {manage_key('create')}\n",
        "GET": lambda: f"ASSIGNED {manage_key('get')}\n" if (k := manage_key('get')) else "NO_KEY\n",
        "UNBLOCK": lambda k: "UNBLOCKED\n" if manage_key('unblock', k) else "ERROR\n",
        "KEEPALIVE": lambda k: "ALIVE\n" if manage_key('keep_alive', k) else "ERROR\n",
    }
    while data := conn.recv(1024):
        cmd, *args = data.decode().strip().split()
        conn.sendall(cmds.get(cmd.upper(), lambda *a: "ERROR\n")(*args).encode())

def start_server():
    threading.Thread(target=cleanup, daemon=True).start()
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 5000))
    s.listen(5)
    while True:
        conn, _ = s.accept()
        threading.Thread(target=handle_client, args=(conn,), daemon=True).start()

start_server()
