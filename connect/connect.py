
import socket

def cekport(target_ip,port):
    for i in range(1,port+1):
          #   Make socket for connection
            client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            client.settimeout(1)
          # Using Connect ex to target ip and port
            result =client.connect_ex((target_ip,i))
            client.settimeout(None)

          # If has connection return 0 and if no connection it will give error number
            if(result == 0):
                 print(f"Port {i} terbuka")

            else: 
                 print(f"Port {i} tertutup")
        
            client.close()

