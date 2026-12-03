import socket
import sys

NAME = "Sreya Veeramachaneni"
EUID = "11675740"

NUM_PINGS = 10
TIMEOUT = 1.0  # seconds to wait for each PONG


def main():
    if len(sys.argv) < 3:
        print("usage: python client.py <hostname> <port>")
        sys.exit(1)

    host = sys.argv[1]
    port = int(sys.argv[2])

    print(f"Name: {NAME} | EUID: {EUID}")

    # create a UDP socket (the client does NOT bind; the OS picks a port)
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    sock.settimeout(TIMEOUT)

    for i in range(1, NUM_PINGS + 1):
        sock.sendto(b"PING", (host, port))
        print(f"{i:<3}: sent PING...", end=" ")
        try:
            data, _ = sock.recvfrom(1024)
            print("received ", data)
        except socket.timeout:
            print("Timed Out")

    sock.close()


if __name__ == "__main__":
    main()
