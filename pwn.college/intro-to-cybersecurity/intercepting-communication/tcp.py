import socket

s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
s.bind(('10.0.0.1', 31337))
s.connect(('10.0.0.2', 31337))
tcp_header = bytearray([
    # src port
    0x7a, 0x69,
    # dest port
    0x7a, 0x69,
    # seq num,
    0x00, 0x00, 0x7a, 0x69,
    # ack num,
    0x00, 0x00, 0x7a, 0x69,
    # data offset (multiple of 4 bytes) (4 bits) + reserved (3 bits) + flags (9 bits)
    0x50, 0x1f,
    # window size
    0x20, 0x00,
    # checksum
    0x92, 0x1d,
    # urgent pointer
    0x00, 0x00,
])
s.send(tcp_header)
