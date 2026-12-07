import socket
import math
import os
from multiprocessing import Process

host = ''
port = 9999

def process_start(connection, address):

    print("Connected to:", address)
    print("Process PID:", os.getpid())

    with connection:
        with connection.makefile('rwb') as stream:

            menu = (
                "\nONLINE CALCULATOR\n"
                "1. Logarithmic (Log)\n"
                "2. Square Root\n"
                "3. Exponential\n"
                "4. Exit\n"
            )

            while True:

                connection.sendall(menu.encode() + b'\x00')

                data = stream.readline()

                if not data:
                    break

                choice = data.decode().strip()

                if choice == '4':
                    connection.sendall(b"Goodbye!\x00")
                    break

                if choice not in ['1', '2', '3']:
                    connection.sendall(b"Invalid choice!\x00")
                    continue

                connection.sendall(b"Enter a number: \x00")

                data = stream.readline()

                if not data:
                    break

                try:

                    number = float(data.decode().strip())

                    if choice == '1':
                        result = math.log10(number)
                        function = "Logarithmic"

                    elif choice == '2':
                        result = math.sqrt(number)
                        function = "Square Root"

                    else:
                        result = math.exp(number)
                        function = "Exponential"

                    reply = f"{function} result: {result:.6f}"

                    print(address, reply)

                except (ValueError, OverflowError):
                    reply = "Invalid number for this function."

                connection.sendall(reply.encode() + b'\x00')

    print("Client disconnected:", address)


if __name__ == '__main__':

    ServerSocket = socket.socket(
        socket.AF_INET, socket.SOCK_STREAM
    )

    ServerSocket.setsockopt(
        socket.SOL_SOCKET, socket.SO_REUSEADDR, 1
    )

    ServerSocket.bind((host, port))
    ServerSocket.listen(5)

    print("Online Calculator Server")
    print("Listening on port", port)

    while True:

        Client, address = ServerSocket.accept()

        p = Process(
            target=process_start,
            args=(Client, address)
        )

        p.start()

        Client.close()
