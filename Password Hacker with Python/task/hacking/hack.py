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
import string
import sys

BUFFER_SIZE = 1024
SYMBOL_SET = string.ascii_lowercase + string.digits

hostname = sys.argv[1]
port = int(sys.argv[2])
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as socket:
    socket.connect((hostname, port))
    password_found = False
    too_many_attempts = False
    successful_password = None
    password_length = 1
    while True:
        for password_chars in itertools.product(SYMBOL_SET, repeat=password_length):
            password = ''.join(password_chars)
            socket.send(password.encode())
            response = socket.recv(BUFFER_SIZE).decode()
            if response == 'Connection success!':
                password_found = True
                successful_password = password
            elif response == 'Too many attempts':
                too_many_attempts = True
            if password_found or too_many_attempts:
                break

        if password_found or too_many_attempts:
            break
        else:
            password_length += 1

    if password_found:
        print(successful_password)

