import socket

host = '192.168.56.10'
port = 9999

def receive_message(stream):

    message = bytearray()

    while True:

        data = stream.read(1)

        if not data:
            raise ConnectionError("Server disconnected")

        if data == b'\x00':
            break

        message.extend(data)

    return message.decode()


ClientSocket = socket.socket()

ClientSocket.connect((host, port))

print("Connected to Calculator Server")

with ClientSocket:
    with ClientSocket.makefile('rb') as stream:

        while True:

            print(receive_message(stream))

            choice = input("Choose an option: ")

            ClientSocket.sendall((choice + "\n").encode())

            if choice == '4':

                print(receive_message(stream))
                break

            if choice not in ['1', '2', '3']:

                print(receive_message(stream))
                continue

            prompt = receive_message(stream)

            number = input(prompt)

            ClientSocket.sendall((number + "\n").encode())

            result = receive_message(stream)

            print(result)

print("Connection closed.")
