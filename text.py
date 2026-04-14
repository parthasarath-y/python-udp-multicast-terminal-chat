import socket
import struct
import threading
import sys

# Secret Room details (Don't change these unless you know UDP)
MCAST_GRP = '224.1.1.1'
MCAST_PORT = 5007
print("this chat is continuos to exit type --exit")
def receiver():
    """Listens for messages from anyone in the lab"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind(('', MCAST_PORT))
    
    # Join the multicast group
    mreq = struct.pack("4sl", socket.inet_aton(MCAST_GRP), socket.INADDR_ANY)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_ADD_MEMBERSHIP, mreq)

    while True:
        data, addr = sock.recvfrom(1024)
        print(f"\r{data.decode('utf-8')}\nMessage: ", end="")

def sender(name):
    """Sends your messages to everyone"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM, socket.IPPROTO_UDP)
    sock.setsockopt(socket.IPPROTO_IP, socket.IP_MULTICAST_TTL, 2)
    
    while True:
        text = input("Message: ")
        if text.lower() == 'exit': break
        msg = f"[{name}]: {text}"
        sock.sendto(msg.encode('utf-8'), (MCAST_GRP, MCAST_PORT))

if __name__ == "__main__":
    user = input("Enter Username: ")
    # Start receiving in the background so you can type and read
    threading.Thread(target=receiver, daemon=True).start()
    sender(user)
