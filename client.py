import socket


HOST  = socket.gethostname()
PORT = 65333

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((HOST, PORT))

# s.bind((HOST, PORT)) #bind maane etai hoite hobe
# s.listen(2) #stack, called back-log

while True:
    msg = input("Client: ")
    if msg == "quit":
        break
    msg = msg.encode('utf-8')
    msglen = len(msg)

    s.send(str(msglen).encode('utf-8'))
    s.send(msg)

    

    reply = s.recv(1024).decode('utf-8')
    print(f"Server: {reply}")

s.close()

