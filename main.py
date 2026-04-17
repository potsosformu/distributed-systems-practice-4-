import socket
import threading
import time
from datetime import datetime

HOST = "127.0.0.1"
PORT = 5000

lock = threading.Lock()
shared_counter = 0


# ================= SERVER =================
def handle_client(conn, addr):
    global shared_counter

    data = conn.recv(65536).decode("utf-8")
    thread_id = threading.get_ident()

    # 🔴 КРИТИЧЕСКАЯ СЕКЦИЯ
    with lock:
        time.sleep(1)

        shared_counter += 1

        log_entry = f"""
=== ENTRY #{shared_counter} ===
Time: {datetime.now()}
Thread ID: {thread_id}
Client: {addr}
Size: {len(data)} bytes
Content:
{data}
----------------------------------------
"""

        with open("server_storage.txt", "a", encoding="utf-8") as f:
            f.write(log_entry)

    print(f"[✓] Данные от {addr} записаны")
    conn.close()


def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(5)

    print("[*] Сервер запущен")

    while True:
        conn, addr = server.accept()
        threading.Thread(target=handle_client, args=(conn, addr)).start()


# ================= CLIENT =================
def send_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = f.read()

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))
    client.sendall(data.encode("utf-8"))
    client.close()

    print(f"[→] Отправлен файл: {file_path}")


# ================= MAIN =================
def main():
    # 1. создаём тестовый файл автоматически
    with open("test.txt", "w", encoding="utf-8") as f:
        f.write("Привет!\nЭто тестовый файл\nОт клиента\n")

    # 2. запускаем сервер
    threading.Thread(target=start_server, daemon=True).start()

    time.sleep(1)  # даём серверу стартовать

    # 3. запускаем несколько клиентов
    threading.Thread(target=send_file, args=("test.txt",)).start()
    threading.Thread(target=send_file, args=("test.txt",)).start()
    threading.Thread(target=send_file, args=("test.txt",)).start()

    # ждём завершения
    time.sleep(5)

    print("\nГотово! Проверь файл server_storage.txt")


if __name__ == "__main__":
    main()