import socket
import threading

# Menyimpan daftar client yang terhubung
clients = []

# Fungsi untuk mengirim pesan ke semua client (broadcast)
def broadcast(message, connection):
    for client in clients:
        if client != connection:
            try:
                client.send(message)
            except:
                client.close()
                if client in clients:
                    clients.remove(client)

# Fungsi untuk menangani client yang terhubung
def handle_client(client_socket, address):
    print(f"[TERHUBUNG] {address} telah bergabung ke chat.")
    while True:
        try:
            message = client_socket.recv(1024)
            if not message:
                break
            print(f"[{address}] {message.decode('utf-8')}")
            broadcast(message, client_socket)
        except:
            print(f"[PUTUS] Koneksi dengan {address} terputus.")
            clients.remove(client_socket)
            client_socket.close()
            break

# Fungsi utama server
def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(("127.0.0.1", 5555))  # IP dan port server
    server.listen()
    print("[SERVER AKTIF] Menunggu koneksi client...")

    while True:
        client_socket, address = server.accept()
        clients.append(client_socket)
        thread = threading.Thread(target=handle_client, args=(client_socket, address))
        thread.start()
        print(f"[JUMLAH CLIENT] {len(clients)} terhubung.")

if __name__ == "__main__":
    main()
