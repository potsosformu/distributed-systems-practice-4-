import socket
import threading
import time
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000

lock = threading.Lock()
shared_counter = 0  # усложнение: общий счетчик записей


def handle_client(conn, addr):
    global shared_counter

    print(f"[+] Подключился клиент: {addr}")

    try:
        data = conn.recv(65536).decode("utf-8")
        if not data:
            return

        thread_id = threading.get_ident()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        data_size = len(data)

        # 🔴 КРИТИЧЕСКАЯ СЕКЦИЯ
        with lock:
            time.sleep(1)  # имитация задержки (увеличивает шанс race condition без lock)

            shared_counter += 1

            log_entry = (
                f"=== ENTRY #{shared_counter} ===\n"
                f"Time: {timestamp}\n"
                f"Thread ID: {thread_id}\n"
                f"Client: {addr}\n"
                f"Size: {data_size} bytes\n"
                f"Content:\n{data}\n"
                f"{'-'*40}\n"
            )

            with open("server_storage.txt", "a", encoding="utf-8") as f:
                f.write(log_entry)

        print(f"[✓] Данные от {addr} записаны")

    finally:
        conn.close()


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)

    print(f"[*] Сервер запущен {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()


if __name__ == "__main__":
    start_server()