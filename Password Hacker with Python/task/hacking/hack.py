# Stage 1
# The algorithm is the following:
#   1. Create a new socket.
#   2. Connect to a host and a port using the socket.
#   3. Send a message from the third command line argument to the host using the socket.
#   4. Receive the server’s response.
#   5. Print the server’s response.
#   6. Close the socket.

import socket
import sys

BUFFER_SIZE = 4096

hostname, port, password = sys.argv[1:4]
socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
socket.connect((hostname, int(port)))
socket.send(password.encode())
response = socket.recv(BUFFER_SIZE)
print(response.decode())
socket.close()
