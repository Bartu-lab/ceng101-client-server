import socket

HOST = "127.0.0.1"
PORT = 5000


def recv_until_newline(sock: socket.socket) -> str:
    buffer = bytearray()
    while True:
        chunk = sock.recv(1024)
        if not chunk:
            break
        buffer.extend(chunk)
        if b"\n" in chunk:
            break
    return buffer.decode("utf-8")


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))

        welcome = recv_until_newline(client_socket).strip()
        print(welcome)

        prompt1 = client_socket.recv(1024).decode("utf-8")
        number1 = input(prompt1).strip()
        client_socket.sendall((number1 + "\n").encode("utf-8"))

        prompt2 = client_socket.recv(1024).decode("utf-8")
        number2 = input(prompt2).strip()
        client_socket.sendall((number2 + "\n").encode("utf-8"))

        result = recv_until_newline(client_socket).strip()
        print(result)


if __name__ == "__main__":
    main()