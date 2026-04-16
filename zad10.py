import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(('interia.pl', 110))
    s.recv(1024)
    s.sendall(b'USER pas2017@interia.pl\r\n')
    s.recv(1024)
    s.sendall(b'PASS P4SInf2017\r\n')
    s.recv(1024)

    s.sendall(b'STAT\r\n')
    msg_count = int(s.recv(1024).decode().split()[1])

    for i in range(1, msg_count + 1):
        s.sendall(f'RETR {i}\r\n'.encode())
        msg_data = b""
        while b"\r\n.\r\n" not in msg_data:
            msg_data += s.recv(4096)
        print(f"--- WIADOMOŚĆ {i} ---")
        print(msg_data.decode(errors='ignore')[:300] + "...\n")

    s.sendall(b'QUIT\r\n')