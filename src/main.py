# Programa de python que con base en una dirección ip obtiene la tabla de rangos y direcciones

# 1. Solicitar IP
# 2. Validar IP
# 3. Obtener primer octeto
# 4. Determinar clase
# 5. Obtener máscara
# 6. Calcular datos de red
# 7. Mostrar tabla

# se debe imprimir:

# IP ingresada:          192.39.42.13
# Clase:                 C
# Máscara:               255.255.255.0
# Prefijo:               /24
# Dirección de red:      192.39.42.0
# Primer host:           192.39.42.1
# Último host:           192.39.42.254
# Broadcast:             192.39.42.255
# Total de direcciones:  256
# Hosts utilizables:     254

# solución propuesta
import sys
import ipaddress
from rich.table import Table
from rich.console import Console

configuracionesPorClaseIp = {
    "A": ("255.0.0.0", 8),
    "B": ("255.255.0.0", 16),
    "C": ("255.255.255.0", 24),
    "D": ("No aplica", 0),
    "E": ("No aplica", 0),
    "Loopback": ("No aplica", 0),
}

class AnalizadorIp:
    # atributos
    ip: ipaddress.IPv4Address
    primer_host: ipaddress.IPv4Address
    ultimo_host: ipaddress.IPv4Address
    Broadcast: ipaddress.IPv4Address
    direccion_red: ipaddress.IPv4Address
    mascara_red: ipaddress.IPv4Address

    primerOcteto: int
    claseIp: str
    mascaraLarga: str
    mascaraCorta: int
    mascara_octetos: list[int]
    hosts_utilizables: int

    bits_host: int 
    hosts_totales: int




    # Constructor
    def __init__(self, _ip: ipaddress.IPv4Address) -> None:
        self.ip = _ip
        self.initPrimerOcteto()
        self.initClaseAndMascara()
        # convierte la mascara larga en una lista de enteros y los asigna
        self.mascara_octetos = [int(octeto) for octeto in self.mascaraLarga.split(".")]
        self.initDireccionRed()
        self.initHosts()
        self.initBroadcast()
        self.initPrimerHost()
        self.initUltimoHost()


    def initPrimerOcteto(self) -> None:
        strIp = str(self.ip)
        self.primerOcteto = int(strIp.split('.')[0])

    def initClaseAndMascara(self) -> None:
        if self.primerOcteto == 127:
            self.claseIp  = "Loopback"
        elif self.primerOcteto <= 126:
            self.claseIp  = "A"
        elif self.primerOcteto <= 191:
            self.claseIp  = "B"
        elif self.primerOcteto <= 223:
            self.claseIp  = "C"
        elif self.primerOcteto <= 239:
            self.claseIp  = "D"
        else:
            self.claseIp  = "E"

        self.mascaraLarga, self.mascaraCorta = configuracionesPorClaseIp[self.claseIp]

    def initDireccionRed(self) -> None:
        red_octetos: list[int] = []
        for ip_octeto, mascara_octeto in zip(list(self.ip.packed), self.mascara_octetos):
            red_octetos.append(ip_octeto & mascara_octeto)
        
        self.direccion_red = ipaddress.IPv4Address(bytes(red_octetos))

    def initPrimerHost(self):
        primer_host_octetos = list(self.direccion_red.packed)
        primer_host_octetos[-1] += 1

        self.primer_host = ipaddress.IPv4Address(bytes(primer_host_octetos))

    def initHosts(self):
        self.bits_host = 32 - self.mascaraCorta
        self.hosts_totales = 2 ** self.bits_host

    def initBroadcast(self):
        self.Broadcast = ipaddress.IPv4Address(int(self.direccion_red) + self.hosts_totales - 1)

    def initUltimoHost(self):
        self.ultimo_host = ipaddress.IPv4Address(int(self.Broadcast) - 1)

# -----------------------------------------------------------

    def printTablaDireccionesIp(self) -> None:
            table = Table(title="Tabla de direcciones ip")
            table.add_column("Campo")
            table.add_column("Valor")
            
            table.add_row("IP ingresada", str(self.ip))
            table.add_row("Clase", self.claseIp)
            table.add_row("Máscara", self.mascaraLarga)
            table.add_row("Prefijo", f"/{self.mascaraCorta}")
            table.add_row("Dirección de red", str(self.direccion_red))
            table.add_row("Primer host", str(self.primer_host))
            table.add_row("Último host", str(self.ultimo_host))
            table.add_row("Broadcast", str(self.Broadcast))
            table.add_row("Total de direcciones", str(self.hosts_totales))
            table.add_row("Hosts utilizables", str(self.hosts_totales - 2))

            console = Console()
            console.print(table)




def solicitaIp() -> ipaddress.IPv4Address:
    # entrada = input("Ingresa una dirección IP: ").strip()
    entrada = sys.argv[1]

    try:
        ip = ipaddress.IPv4Address(entrada)
        print("IP válida:", ip)
        return ip
    except ValueError:
        raise ValueError("IP inválida")


def main():
    ip = solicitaIp()
    objAnalizadorIp: AnalizadorIp = AnalizadorIp(ip) 

    objAnalizadorIp.printTablaDireccionesIp()

if __name__ == "__main__":
    main()