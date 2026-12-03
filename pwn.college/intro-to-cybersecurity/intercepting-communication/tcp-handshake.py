import socket
import struct

def calculate_tcp_checksum(
    src_ip: str, dst_ip: str, tcp_segment: bytearray
) -> bytes:
    segment = bytearray(tcp_segment)
    segment[16:18] = b'\x00\x00'

    pseudo_header = struct.pack(
        '!4s4sBBH',
        socket.inet_aton(src_ip),
        socket.inet_aton(dst_ip),
        0,
        socket.IPPROTO_TCP,
        len(segment),
    )

    data = pseudo_header + segment
    if len(data) % 2 != 0:
        data += b'\x00'

    checksum = 0
    for i in range(0, len(data), 2):
        checksum += (data[i] << 8) + data[i + 1]

    while checksum >> 16:
        checksum = (checksum & 0xFFFF) + (checksum >> 16)

    # Return as 2-byte big-endian bytes (e.g., b'\x92\x1d')
    return (~checksum & 0xFFFF).to_bytes(2, 'big')

src_ip = '10.0.0.1' 
dst_ip = '10.0.0.2'
s = socket.socket(socket.AF_INET, socket.SOCK_RAW, socket.IPPROTO_TCP)
s.bind((src_ip, 31337))
s.connect((dst_ip, 31337))
tcp_header = bytearray([
    # src port
    0x7a, 0x69,
    # dest port
    0x7a, 0x69,
    # seq num,
    0x00, 0x00, 0x7a, 0x69,
    # ack num,
    0x00, 0x00, 0x00, 0x00,
    # data offset (multiple of 4 bytes) (4 bits) + reserved (3 bits) + flags (9 bits)
    0x50, 0x02,
    # window size
    0x20, 0x00,
    # checksum
    0x0c, 0xa4,
    # urgent pointer
    0x00, 0x00,
])
s.send(tcp_header)
data = s.recv(1024)
print(data.hex(' '))
print(data[24:28].hex(' '))
tcp_header[4:8] = data[24:28]
tcp_header[7] += 1
tcp_header[8:12] = data[24:28]
tcp_header[13] = 0x10
tcp_header[16:18] = calculate_tcp_checksum(src_ip, dst_ip, tcp_header)
print(tcp_header.hex(' '))
s.send(tcp_header)
