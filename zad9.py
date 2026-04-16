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
    najwieksze_id = max(lines, key=lambda x: int(x.split()[1])).split()[0]

    s.sendall(f'RETR {najwieksze_id}\r\n'.encode())
    msg_data = b""
    while b"\r\n.\r\n" not in msg_data:
        msg_data += s.recv(4096)

    print(msg_data.decode(errors='ignore'))
    s.sendall(b'QUIT\r\n')