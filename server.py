import random
import socket
import sys


NAME = "Sreya Veeramachaneni"
EUID = "11675740"

DROP_RATE = 0.30  # drop 30% of packets


def main():
    if len(sys.argv) < 2:
        print("usage: python server.py <port> [hostname]")
        sys.exit(1)

    port = int(sys.argv[1])
    # bind to this machine's hostname (or one given on the command line)
    host = sys.argv[2] if len(sys.argv) > 2 else socket.gethostname()

    print(f"Name: {NAME} | EUID: {EUID}")

    # create a UDP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.bind((host, port))
    print(f"[server] : bound to {host}:{port}")
    print("[server] : ready to accept data...")

    # wait for messages forever
    while True:
        data, addr = sock.recvfrom(1024)
        message = data.decode()

        if message == "PING":
            print("[client] : PING")
            if random.random() < DROP_RATE:
                # "drop" the packet: just don't reply
                print("[server] : packet dropped")
            else:
                sock.sendto(b"PONG", addr)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n[server] : shutting down")
