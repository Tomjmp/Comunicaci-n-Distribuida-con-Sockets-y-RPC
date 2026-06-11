import socket
import sys

HOST = "127.0.0.1"
PUERTO = 5000
TIEMPO_ESPERA = 10


def iniciar_cliente():
    mensaje = input("Escriba el mensaje para el servidor: ").strip()
    if not mensaje:
        print("El mensaje no puede estar vacío.")
        sys.exit(1)
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
            cliente.settimeout(TIEMPO_ESPERA)
            cliente.connect((HOST, PUERTO))
            print(f"Conectado al servidor {HOST}:{PUERTO}")
            cliente.sendall(mensaje.encode("utf-8"))
            print("Mensaje enviado. Esperando confirmación...")
            respuesta = cliente.recv(1024)
            if not respuesta:
                print("El servidor cerró la conexión sin responder.")
                sys.exit(1)
            print(f"Respuesta del servidor: {respuesta.decode('utf-8')}")
    except ConnectionRefusedError:
        print("No fue posible conectar con el servidor. Verifique que esté en ejecución.")
        sys.exit(1)
    except socket.timeout:
        print("El servidor no respondió dentro del tiempo de espera.")
        sys.exit(1)
    except OSError as error:
        print(f"Error de comunicación: {error}")
        sys.exit(1)


if __name__ == "__main__":
    iniciar_cliente()
