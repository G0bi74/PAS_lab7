import socket
import email

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect(('interia.pl', 110))
    s.recv(1024)
    s.sendall(b'USER pas2017@interia.pl\r\n')
    s.recv(1024)
    s.sendall(b'PASS P4SInf2017\r\n')
    s.recv(1024)

    # Podmień cyfrę '1' na ID maila z obrazkiem
    s.sendall(b'RETR 1\r\n')
    data = b""
    while b"\r\n.\r\n" not in data:
        data += s.recv(4096)

    msg = email.message_from_bytes(data)
    for part in msg.walk():
        if part.get_content_maintype() == 'image':
            filename = part.get_filename()
            if filename:
                with open(filename, 'wb') as f:
                    f.write(part.get_payload(decode=True))
                print(f"Zapisano: {filename}")

    s.sendall(b'QUIT\r\n')