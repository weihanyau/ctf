import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
s.bind(("10.0.0.1", 31337))
s.sendto(b"FLAG", ("10.0.0.2", 31338))
