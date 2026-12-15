from scapy.layers.inet import IP, UDP
from scapy.sendrecv import send

packets = [
    IP(src="10.0.0.3", dst="10.0.0.2")
    / UDP(sport=31337, dport=i)
    / "FLAG:10.0.0.1:31337"
    for i in range(1, 65536)
]

send(packets, verbose=False)
