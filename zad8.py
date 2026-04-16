import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(('interia.pl', 110))
    s.recv(1024)
    s.sendall(b'USER pas2017@interia.pl\r\n')
    s.recv(1024)
    s.sendall(b'PASS P4SInf2017\r\n')
    s.recv(1024)

    s.sendall(b'LIST\r\n')
    data = b""
    while b"\r\n.\r\n" not in data:
        data += s.recv(4096)

    lines = data.decode().split('\r\n')[1:-2]
    for line in lines:
        msg_id, size = line.split()
        print(f"Wiadomość {msg_id}: {size} bajtów")
    s.sendall(b'QUIT\r\n')