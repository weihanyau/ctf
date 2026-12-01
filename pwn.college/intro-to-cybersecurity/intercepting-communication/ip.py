import socket

s = socket.socket(socket.AF_PACKET, socket.SOCK_RAW)
s.bind(("eth0", socket.ETH_P_ALL))
eth_frame = bytearray([
    # ETH packet
    # Destination Mac
    0xd6, 0xb0, 0xf6, 0xbc, 0x15, 0xb0,
    # Source Mac
    0x66, 0xb3, 0x54, 0x8f, 0x29, 0xe0,
    # Ether type
    0x08, 0x00,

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
s.send(eth_frame)
