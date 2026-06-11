import sys
import xmlrpc.client

URL_SERVIDOR = "http://127.0.0.1:8000/RPC2"


def solicitar_numero():
    while True:
        entrada = input("Ingrese un número entero: ").strip()
        try:
            return int(entrada)
        except ValueError:
            print("Entrada no válida. Debe ingresar un número entero.")


def iniciar_cliente():
    numero = solicitar_numero()
    try:
        servidor = xmlrpc.client.ServerProxy(URL_SERVIDOR)
        print(f"Llamando a la función remota calcular_cuadrado({numero})...")
        resultado = servidor.calcular_cuadrado(numero)
        print(f"El cuadrado de {numero} es {resultado}")
    except ConnectionRefusedError:
        print("No fue posible conectar con el servidor RPC. Verifique que esté en ejecución.")
        sys.exit(1)
    except xmlrpc.client.Fault as fallo:
        print(f"Error remoto: {fallo.faultString}")
        sys.exit(1)
    except xmlrpc.client.ProtocolError as error:
        print(f"Error de protocolo: {error.errmsg}")
        sys.exit(1)
    except OSError as error:
        print(f"Error de comunicación: {error}")
        sys.exit(1)


if __name__ == "__main__":
    iniciar_cliente()
