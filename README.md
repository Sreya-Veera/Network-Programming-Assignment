# Network-Programming-Assignment

# Network-Programming-Assignment


Author: Sreya Veeramachaneni 

A simple UDP client/server in Python 3. The client sends 10 `PING` messages.
The server replies `PONG` 70% of the time and drops the packet (sends nothing)
30% of the time. The client waits up to 1 second for each reply and reports
either the `PONG` it received or `Timed Out`.

## Requirements

- Python 3 (no extra packages; uses only `socket`, `sys`, `random`)

## How to run

Open **two terminals** in the project folder.

**Terminal 1 – start the server** (pick any free port, e.g. 8008):

```
python server.py 8008
```

The server binds to your machine's hostname and waits forever for messages.
Stop it with `Ctrl+C`.

**Terminal 2 – run the client** with the same hostname and port:

```
python client.py $(hostname) 8008
```

(On Windows, replace `$(hostname)` with your computer's name, which you can
see by running `hostname`.)

### If the hostname doesn't resolve

Run both on localhost instead:

```
python server.py 8008 127.0.0.1
python client.py 127.0.0.1 8008
```

## Example output

Client:
```
1  : sent PING... received  b'PONG'
2  : sent PING... Timed Out
...
```

Server:
```
[server] : ready to accept data...
[client] : PING
[server] : packet dropped
...
```
