import socket

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(('interia.pl', 110))
    s.recv(1024)
    s.sendall(b'USER pas2017@interia.pl\r\n')
    s.recv(1024)
    s.sendall(b'PASS P4SInf2017\r\n')
    s.recv(1024)

    s.sendall(b'STAT\r\n')
    stat = s.recv(1024).decode()
    print(f"Całkowity rozmiar (bajty): {stat.split()[2]}")
    s.sendall(b'QUIT\r\n')