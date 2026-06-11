import socket

HOST = "127.0.0.1"
PUERTO = 5000


def iniciar_servidor():
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
            servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            servidor.bind((HOST, PUERTO))
            servidor.listen()
            print(f"Servidor escuchando en {HOST}:{PUERTO}...")
            while True:
                conexion, direccion = servidor.accept()
                with conexion:
                    print(f"Conexión establecida desde {direccion[0]}:{direccion[1]}")
                    try:
                        datos = conexion.recv(1024)
                        if not datos:
                            print("El cliente cerró la conexión sin enviar datos.")
                            continue
                        mensaje = datos.decode("utf-8")
                        print(f"Mensaje recibido: {mensaje}")
                        respuesta = f"Confirmación: el servidor recibió el mensaje '{mensaje}'"
                        conexion.sendall(respuesta.encode("utf-8"))
                        print("Confirmación enviada al cliente.")
                    except (ConnectionResetError, BrokenPipeError) as error:
                        print(f"Error de comunicación con el cliente: {error}")
                    except UnicodeDecodeError:
                        print("Error: el mensaje recibido no tiene una codificación válida.")
    except OSError as error:
        print(f"Error al iniciar el servidor: {error}")
    except KeyboardInterrupt:
        print("\nServidor detenido por el usuario.")


if __name__ == "__main__":
    iniciar_servidor()
