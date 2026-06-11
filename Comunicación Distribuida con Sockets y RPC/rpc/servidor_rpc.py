from xmlrpc.server import SimpleXMLRPCRequestHandler, SimpleXMLRPCServer

HOST = "127.0.0.1"
PUERTO = 8000


class ManejadorPeticiones(SimpleXMLRPCRequestHandler):
    rpc_paths = ("/RPC2",)


def calcular_cuadrado(numero):
    if not isinstance(numero, int):
        raise ValueError("El parámetro recibido debe ser un número entero.")
    return numero * numero


def iniciar_servidor():
    try:
        with SimpleXMLRPCServer((HOST, PUERTO), requestHandler=ManejadorPeticiones) as servidor:
            servidor.register_introspection_functions()
            servidor.register_function(calcular_cuadrado, "calcular_cuadrado")
            print(f"Servidor RPC escuchando en {HOST}:{PUERTO}...")
            print("Función remota registrada: calcular_cuadrado(numero)")
            servidor.serve_forever()
    except OSError as error:
        print(f"Error al iniciar el servidor RPC: {error}")
    except KeyboardInterrupt:
        print("\nServidor RPC detenido por el usuario.")


if __name__ == "__main__":
    iniciar_servidor()
