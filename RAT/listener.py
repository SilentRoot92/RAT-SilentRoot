import socket
import sys

def main():
    try:
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(('0.0.0.0', 4444))
        server.listen(1)
        
        print("[+] Listener iniciado en 0.0.0.0:4444")
        client, addr = server.accept()
        print(f"[+] Conexión desde {addr[0]}:{addr[1]}")
        
        # Mostrar mensaje de bienvenida
        data = client.recv(4096).decode()
        print(data, end='')
        
        while True:
            cmd = input()
            if cmd.lower() == 'exit':
                client.send(b'exit')
                break
            
            # Enviar comando con nuevo formato
            client.send(f"{cmd}\n".encode())
            
            # Recibir respuesta
            response = client.recv(8192).decode()
            print(response, end='')
            
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        client.close()
        server.close()

if __name__ == "__main__":
    main()
        
        









