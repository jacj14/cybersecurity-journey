import socket # Permite crear conexiones de red, enviar informacion y recibir datos utilizando diferentes protocolos
import sys # Permite acceder a determinadas funciones del interprete de Python (sys.argv) para recibir argumentos desde la terminal
import ipaddress # Permite trabajar con direcciones IP


# Funcion para verificar si un puerto TCP esta abierto, recibe dos parametros, IP y puerto
def escaner_puerto(ip, puerto): 

    try:

        # Crear un socket con TCP y IPv4
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:

           # Establecer un tiempo de espera de 1 segundo
            sock.settimeout(1)

            # Intenta establecer una conexion TCP con la IP y puerto especificado (recibe una tupla)
            resultado = sock.connect_ex((ip, puerto))

            # Devuelve True si la conexion fue exitosa
            return resultado == 0

    except OSError:
        return False

# Funcion principal del programa
def main():

    # Comporobar si se proporcionaron los argumentos necesarios
    if len(sys.argv) == 4:
         
         ip = sys.argv[1]
         puerto_inicio = int(sys.argv[2])
         puerto_fin = int(sys.argv[3])

    # Si no hay argumentos solicitarlos manualmente
    elif len(sys.argv) == 1:

        ip = input("Introduce la direccion IP: ")
        puerto_inicio = int(input("Puerto Inicio: "))
        puerto_fin = int(input("Puerto Final: "))

    else:
        print("Uso: python3 escaner_puertos.py IP INICIO FIN")
        return

    # Validar la direccion IPv4
    
    try:

        direccion = ipaddress.ip_address(ip)

        if direccion.version != 4:
            print("Error, solo se adminten direcciones IPv4")
            return

    except ValueError:
        print("Direccion IP no valida")
        return    

    # validar el rango de puertos
    if not (1 <= puerto_inicio <= puerto_fin <= 65535):
        print("Error: El rango de puertos no es valido")
        return

    print(f"\nIniciando escaneo de {ip}")
    print(f"Rango {puerto_inicio} - {puerto_fin} \n")

    puertos_abiertos = []

    # Recorrer todos los puertos del rango
    for puerto in range(puerto_inicio, puerto_fin +1):

        # Comprobar si el puerto esta abierto
        if escaner_puerto(ip, puerto):

            print(f"Puerto {puerto} esta ABIERTO")

            # Guardar el puerto encontrado en la lista de puertos abiertos
            puertos_abiertos.append(puerto)

    # Mostrar el resultado del escaneo

    print("Escaneo finalizado")

    print(f"Total de puertos abiertos: {len(puertos_abiertos)}")

# Punto de entrada al programa
if __name__== "__main__":

    try:
        main()

    except ValueError:
        print("Error: los puertos deben ser numeros enteros")

    except KeyboardInterrupt:
        print("\nEscaneo interrumpido por el usuario")

