import socket
import connect.connect as con



target_host_name = input("Masukkan host name atau domain : ")

# Check if host name is available
try :
    target_ip = socket.gethostbyname(target_host_name)
    print(target_ip)
    con.cekport(target_ip,500)

    

except :
    print("Tidak dapat menemukan host yang diberikan")



         

    
