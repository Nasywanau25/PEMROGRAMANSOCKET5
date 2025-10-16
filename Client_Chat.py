import socket
import threading

# Fungsi untuk menerima pesan dari server
def receive_messages(client):
    while True:
        try:
            message = client.recv(1024).decode()
            if not message:
                break
            print(message)
        except:
            print("Koneksi ke server terputus.")
            client.close()
            break

# Fungsi untuk mengirim pesan ke server
def send_messages(client):
    while True:
        message = input("")
        client.send(message.encode())

def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect(("127.0.0.1", 5555))
        print("Terhubung ke server.")
    except:
        print("Gagal terhubung ke server.")
        return

    # Thread untuk menerima dan mengirim pesan
    receive_thread = threading.Thread(target=receive_messages, args=(client,))
    receive_thread.start()

    send_thread = threading.Thread(target=send_messages, args=(client,))
    send_thread.start()

if __name__ == "__main__":
    main()
