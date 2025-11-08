import sys
import nmap
# ip=input("ingrese la ip a escanear")
ip= '186.0.171.84'
portScan=nmap.PortScanner();
resultados=portScan.scan(ip);
# print(resultados);
# for host in nm.all_hosts():
#     print('----------------------------------------------------')
print('Host : %s' % ip)
print('State : %s' % portScan[ip].state())
for proto in portScan[ip].all_protocols():
    print('----------')
    print('Protocol : %s' % proto)
    lport = portScan[ip][proto].keys()
    sorted(lport)
    for port in lport:
        print ('port : %s\tstate : %s' % (port, portScan[ip][proto][port]['state']))