import sys
import socket
# ip=input("ingrese la ip a escanear")
ip= '186.0.171.84'
def escanearPuertos(ip):
    cantPuertos=65535
    puertosAbiertos=[]
    puertosCerrados=[]
    for puerto in range (1, cantPuertos):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        result=sock.connect_ex((ip, puerto))

        if result==0:
            puertosAbiertos.append(puerto)
        else:
            puertosCerrados.append(puerto)
        sock.close()
    return puertosAbiertos
puertosPermitidos=escanearPuertos(ip)
print(puertosPermitidos)
