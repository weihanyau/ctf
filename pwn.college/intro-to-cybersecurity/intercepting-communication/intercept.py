import socket

sock = socket.socket()
sock.bind(("10.0.0.3", 31337))
sock.listen()
while True:
    try:
        conn, _ = sock.accept()
        packet = conn.recv(1024)
        print(packet)
        conn.close()
    except ConnectionError:
        continue
