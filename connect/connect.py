
import socket

def cekport(target_ip,port):
    for i in range(1,port+1):
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.settimeout(1)
            result =client.connect_ex((target_ip,i))
            client.settimeout(None)

            if(result == 0):
                 print(f"Port {i} terbuka")

            else: 
                 print(f"Port {i} tertutup")
        
            client.close()

