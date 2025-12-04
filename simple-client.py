import socket

SERVER_HOST = socket.gethostbyname("www.google.com")
SERVER_PORT = 80 # web-server er port address always 80?

print((SERVER_HOST, SERVER_PORT))

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # AF_INET means IP4 diye connect  korbo
                                # SOCK_STREAM=TCP PROTOCOL
s.connect((SERVER_HOST, SERVER_PORT))

msg = "GET / HTTP/1.1\n\n"
# msg contains string
# but socket library uses byte-string? byte-string one type of data-type
# convert korte hobe
s.send(msg.encode('utf-8'))

response = s.recv(1024).decode('utf-8') #1024 represents maximum capacity of 1024 bytes

print(response)

s.close()

