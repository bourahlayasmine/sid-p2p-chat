import socket
import threading

clients = []

def handle_client(client_socket, address):
    print(f"[NEW CONNECTION] {address} connected.")
    while True:
        try:
            message = client_socket.recv(1024).decode("utf-8")
            if not message:
                break
            print(f"{address}: {message}")
            broadcast(message, client_socket)
        except:
            break
    print(f"[DISCONNECTED] {address}")
    try:
        clients.remove(client_socket)
    except ValueError:
        pass
    client_socket.close()

def broadcast(message, sender_socket):
    for client in clients:
        if client != sender_socket:
            try:
                client.send(message.encode("utf-8"))
            except:
                pass

def start_server(host="0.0.0.0", port=5555):
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((host, port))
    server.listen()
    print(f"[SERVER STARTED] Listening on {host}:{port}")
    while True:
        client_socket, address = server.accept()
        clients.append(client_socket)
        thread = threading.Thread(target=handle_client, args=(client_socket, address), daemon=True)
        thread.start()

if __name__ == "__main__":
    start_server()
