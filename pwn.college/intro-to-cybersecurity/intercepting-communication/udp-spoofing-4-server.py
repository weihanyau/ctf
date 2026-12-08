import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
s.bind(("10.0.0.1", 31337))
data = s.recv(1024)
print(data)
