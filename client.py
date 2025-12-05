import socket
import threading

def receive_messages(sock):
    while True:
        try:
            message = sock.recv(1024).decode("utf-8")
            if not message:
                print("Server closed connection.")
                break
            print(message)
        except:
            print("Disconnected from server.")
            break

def start_client(server_ip="127.0.0.1", server_port=5555):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((server_ip, server_port))
    print(f"Connected to server {server_ip}:{server_port}")

    thread = threading.Thread(target=receive_messages, args=(client,), daemon=True)
    thread.start()

    try:
        while True:
            message = input()
            if message.lower() == "quit":
                break
            try:
                client.send(message.encode("utf-8"))
            except:
                print("Failed to send message.")
                break
    except KeyboardInterrupt:
        pass
    finally:
        client.close()
        print("Client stopped.")

if __name__ == "__main__":
    start_client("127.0.0.1", 5555)
