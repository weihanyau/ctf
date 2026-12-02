import socket

s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_RAW)
s.bind(('10.0.0.1', 0))
s.connect(('10.0.0.2', 0))
ip_header = bytearray([
    # IP 
    # version & internet header length
    0x45,
    # differentiated service field
    0x00, 
    # length
    0x00, 0x14,
    # identification
    0x00, 0x00,
    # fragment
    0x40, 0x00, 
    # ttl
    0x40,
    # protocol
    0xff,
    # header checksum
    0x25, 0xe9,
    # source ip
    0x0a, 0x00, 0x00, 0x01,
    # dest ip
    0x0a, 0x00, 0x00, 0x02
])
s.send(ip_header)
