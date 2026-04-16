import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind(('127.0.0.1', 110))
    s.listen(1)
    print("Serwer POP3 nasłuchuje na 127.0.0.1:110")

    conn, addr = s.accept()
    with conn:
        conn.sendall(b"+OK Fake POP3 server ready\r\n")
        while True:
            data = conn.recv(1024)
            if not data: break

            cmd = data.decode().strip().upper()

            if cmd.startswith("USER") or cmd.startswith("PASS"):
                conn.sendall(b"+OK\r\n")
            elif cmd == "STAT":
                conn.sendall(b"+OK 2 300\r\n")
            elif cmd == "LIST":
                conn.sendall(b"+OK 2 messages\r\n1 150\r\n2 150\r\n.\r\n")
            elif cmd.startswith("RETR"):
                conn.sendall(b"+OK 150 octets\r\nTresc wiadomosci\r\n.\r\n")
            elif cmd == "QUIT":
                conn.sendall(b"+OK Bye\r\n")
                break
            else:
                conn.sendall(b"-ERR Unknown command\r\n")