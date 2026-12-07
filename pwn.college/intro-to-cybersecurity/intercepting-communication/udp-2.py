import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
s.bind(("10.0.0.1", 31338))
s.connect(("10.0.0.2", 31337))
s.send(b"Hello, World!\n")
res = s.recv(1024)
print(res)
