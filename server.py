import socket

HOST = "127.0.0.1"
PORT = 5000


def recv_line(conn: socket.socket) -> str:
    chunks = []
    while True:
        data = conn.recv(1024)
        if not data:
            break
        chunks.append(data)
        if b"\n" in data:
            break
    return b"".join(chunks).decode("utf-8").strip()


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(1)
        print(f"Sunucu {HOST}:{PORT} adresinde baglanti bekliyor...")

        conn, addr = server_socket.accept()
        with conn:
            print(f"Baglanti kabul edildi: {addr}")
            conn.sendall(b"Hos geldiniz! Iki sayiyi toplayacagiz.\n")

            conn.sendall(b"Birinci sayiyi girin: ")
            first_raw = recv_line(conn)

            conn.sendall(b"Ikinci sayiyi girin: ")
            second_raw = recv_line(conn)

            try:
                number1 = float(first_raw)
                number2 = float(second_raw)
                total = number1 + number2
                result_text = f"Toplam: {int(total) if total.is_integer() else total}\n"
            except ValueError:
                result_text = "Hata: geçersiz sayi.\n"

            conn.sendall(result_text.encode("utf-8"))
            print("Sonuc gonderildi, baglanti kapatiliyor.")


if __name__ == "__main__":
    main()