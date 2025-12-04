import socket
import threading


#first part of socket address is IP address 
HOST  = socket.gethostname()
PORT = 65333 #dynamic range er jekono ekta port
# jehetu local env e kaaj kortesi, matter kore na


s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#s.connect((HOST, PORT)) why not connecting?

s.bind((HOST, PORT)) #bind maane etai hoite hobe
s.listen(2) #stack, called back-log

def handle_client(conn, addr):


# while True:
    #conn, addr = s.accept()
    print(f"Connected with {addr}")
    while True:
        datalen = int(conn.recv(11).decode('utf-8'))
        data = conn.recv(1024).decode('utf-8')
        if not data:
            break
        reply = data.upper()
        conn.send(reply.encode('utf-8'))

    conn.close()
    print("Connection closed")
    #break

while True:
    conn, addr = s.accept()
    thread = threading.Thread(target=handle_client, args=(conn,addr))
    thread.start()



