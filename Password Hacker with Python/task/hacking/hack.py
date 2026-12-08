# Stage 1
# The algorithm is the following:
#   1. Create a new socket.
#   2. Connect to a host and a port using the socket.
#   3. Send a message from the third command line argument to the host using the socket.
#   4. Receive the server’s response.
#   5. Print the server’s response.
#   6. Close the socket.

# Stage 2
# In this stage, you should write a program that:
#   1. Parses the command line and gets two arguments that are IP address and port.
#   2. Tries different passwords until it finds the correct one.
#   3. Prints the password it found.

# Stage 3
# In this stage, you should write a program that:
#   1. Parses the command line and gets two arguments that are IP address and port.
#   2. Finds the correct password using the list of typical passwords.
#   3. Prints the password it found.


import itertools
import socket
import sys

BUFFER_SIZE = 1024
DICTIONARY_FILE = '../data/hyperskill_passwords.txt'

def reconnect(hostname, port, old_socket=None):
    if old_socket:
        old_socket.shutdown(socket.SHUT_RDWR)
        old_socket.close()

    new_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    new_socket.connect((hostname, port))
    return new_socket

hostname = sys.argv[1]
port = int(sys.argv[2])
password_found = False
too_many_attempts = False
need_to_connect = True
server_socket = None
successful_password = None

# Dictionary-based brute force generator
with open(DICTIONARY_FILE, 'r') as f:
    while not password_found:
        if need_to_connect:
            server_socket = reconnect(hostname, port, server_socket)
            need_to_connect = False

        while not password_found:
            candidate = f.readline(BUFFER_SIZE).strip()
            character_list = []
            for c in candidate:
                if c.isalpha():
                    character_list.append([c.upper(), c.lower()])
                else:
                    character_list.append([c])
            for password_chars in itertools.product(*character_list):
                password = ''.join(password_chars)

                # Guts of loop stay the same
                server_socket.send(password.encode())
                response = server_socket.recv(BUFFER_SIZE).decode()
                if response == 'Connection success!':
                    password_found = True
                    successful_password = password
                elif response == 'Too many attempts':
                    too_many_attempts = True
                    need_to_connect = True
                if password_found or too_many_attempts:
                    break

        if password_found or too_many_attempts:
            break

    if password_found:
        print(successful_password)

    if server_socket is not None:
        server_socket.close()