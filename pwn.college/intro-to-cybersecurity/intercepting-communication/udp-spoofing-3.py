import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
s.bind(("10.0.0.1", 31337))
for i in range(65535):
    s.sendto(b"FLAG:10.0.0.1:31337", ("10.0.0.2", i + 1))
data = s.recv(1024)
print(data)
