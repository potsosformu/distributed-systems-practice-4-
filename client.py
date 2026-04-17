import socket
import sys

HOST = "127.0.0.1"
PORT = 5000


def send_file(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        data = f.read()

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    client.sendall(data.encode("utf-8"))
    client.close()

    print("[✓] Файл отправлен")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Использование: python client.py <file.txt>")
    else:
        send_file(sys.argv[1])