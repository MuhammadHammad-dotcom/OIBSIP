"""
Oasis Infobyte Internship - Task 5: Chat Application (Sockets & Threading)
Author: Muhammad Hammad
Domain: Python Programming
"""

import socket
import threading
import sys

class ChatSystem:
    def __init__(self, host='127.0.0.1', port=55555):
        self.host = host
        self.port = port

    def handle_incoming_messages(self, connection):
        """Continuously listens for incoming data stream over the allocated sockets"""
        while True:
            try:
                message = connection.recv(1024).decode('utf-8')
                if not message:
                    print("\n[System Notice]: Connection closed by the remote user.")
                    break
                print(f"\n{message}")
                print("[You]: ", end="", flush=True)  
            except ConnectionResetError:
                print("\n[System Notice]: Connection was abruptly lost.")
                break
        connection.close()

    def start_server(self):
        """Initializes a server channel instance awaiting peer connection requests"""
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.bind((self.host, self.port))
        server_socket.listen(1)
        
        print(f"[Server Status]: Server active on {self.host}:{self.port}")
        print("Waiting for a peer connection...")
        
        conn, addr = server_socket.accept()
        print(f"[Success]: Connected with peer at {addr}")
        
        conn.send("Connected to Hammad's Server Room.".encode('utf-8'))
        
        # Fire background thread tracking stream messages
        threading.Thread(target=self.handle_incoming_messages, args=(conn,), daemon=True).start()
        
        while True:
            try:
                msg = input("[You]: ")
                if msg.lower() == 'exit':
                    break
                conn.send(f"[Server User]: {msg}".encode('utf-8'))
            except KeyboardInterrupt:
                break
        conn.close()
        print("[System Notice]: Server terminated.")

    def start_client(self):
        """Attempts connection string resolution with local hosting thread"""
        client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        try:
            client_socket.connect((self.host, self.port))
            print(f"[Client Status]: Successfully connected to chat server at {self.host}:{self.port}")
        except ConnectionRefusedError:
            print("[Error]: Could not find any active server room. Start the server first!")
            return

        threading.Thread(target=self.handle_incoming_messages, args=(client_socket,), daemon=True).start()
        
        while True:
            try:
                msg = input("[You]: ")
                if msg.lower() == 'exit':
                    break
                client_socket.send(f"[Client User]: {msg}".encode('utf-8'))
            except KeyboardInterrupt:
                break
        client_socket.close()
        print("[System Notice]: Client disconnected.")

if __name__ == "__main__":
    chat_node = ChatSystem()
    
    print("=== MULTI-USER CORE CHAT APPLICATION ===")
    print("1. Start Chat Room (Server)")
    print("2. Join Existing Room (Client)")
    
    choice = input("Select mode (1 or 2): ").strip()
    
    if choice == '1':
        chat_node.start_server()
    elif choice == '2':
        chat_node.start_client()
    else:
        print("Invalid allocation. Exiting engine.")