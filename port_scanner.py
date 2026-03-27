import socket
import ipaddress
import threading

class PortScanner:

    def __init__(self):
        self.open_ports = []
        self.lock = threading.Lock()

    services = {
        20: "FTP (Data)",
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        67: "DHCP",
        68: "DHCP",
        69: "TFTP",
        80: "HTTP",
        110: "POP3",
        119: "NNTP",
        123: "NTP",
        143: "IMAP",
        161: "SNMP",
        194: "IRC",
        389: "LDAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL",
        3389: "RDP"
    }

    def __create_connection(self, num_ports):

        connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        if num_ports <= 100: connection.settimeout(1)
        elif num_ports <= 1000: connection.settimeout(0.8)
        elif num_ports <= 10000: connection.settimeout(0.65)
        elif num_ports <= 30000: connection.settimeout(0.5)
        else: connection.settimeout(0.4)
        return connection

    def port_scan(self, port, target_ip, num_ports):

        connection = self.__create_connection(num_ports)

        try:
            connection.connect((target_ip, port))
            with self.lock:
                self.open_ports.append((port, self.services.get(port, 'Unknown')))

        except socket.error:
            pass

        finally:
            connection.close()

ps = PortScanner()
while True:
    target_ip = input("Enter Target IP: ").strip()
    first_port = input("Enter first port: ").strip()
    second_port = input("Enter second port: ").strip()

    try:
        ipaddress.ip_address(target_ip)

    except ValueError:
        print("Invalid IP address, please try again")
        continue

    if first_port.isdigit() and second_port.isdigit():
        first_port = int(first_port)
        second_port = int(second_port)
        if not (1 <= first_port <= 65535 and 1 <= second_port <= 65535):
            print("Ports must be between 1 and 65535, please try again")
            continue
        elif first_port > second_port:
            print("First port must be less than the second port, please try again")
            continue
        break
    else:
        print("Invalid port, please enter a valid port (numbers only)")

print(f"\nScanning {target_ip} from ports {first_port} to {second_port}...\n")

num_ports = second_port - first_port + 1
threads = []
for port in range(first_port, second_port + 1):
    thread = threading.Thread(target=ps.port_scan, args=(port, target_ip, num_ports))
    thread.start()
    threads.append(thread)

for thread in threads:
    thread.join()

print(f"\n{ps.open_ports}")
print("\nScan complete.")
