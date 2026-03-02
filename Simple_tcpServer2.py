from socket import *
import time

# =====================
# Cifra de César
# =====================
def caesar_encrypt(data, shift):
    return bytes((b + shift) % 256 for b in data)

def caesar_decrypt(data, shift):
    return bytes((b - shift) % 256 for b in data)

# =====================
# Diffie-Hellman
# =====================
def gerar_parametros():
    p = 7919  # primo
    g = 2
    return p, g

def gerar_shift(shared):
    return (shared % 255) + 1


serverPort = 12500
serverSocket = socket(AF_INET,SOCK_STREAM)
serverSocket.bind(("",serverPort))
serverSocket.listen(5)

print("TCP Server com Diffie-Hellman + César\n")

connectionSocket, addr = serverSocket.accept()

# --- Diffie-Hellman ---
p, g = gerar_parametros()

# Envia p e g
connectionSocket.send(bytes(f"{p},{g}", "utf-8"))

# Segredo do servidor
b = int(time.time()) % (p-2) + 1
B = pow(g, b, p)

# Recebe A do cliente
A = int(str(connectionSocket.recv(65000), "utf-8"))

# Envia B
connectionSocket.send(bytes(str(B), "utf-8"))

shared = pow(A, b, p)
shift = gerar_shift(shared)

print("Shift gerado:", shift)

# --- Comunicação Criptografada ---
while True:
    sentence = connectionSocket.recv(65000)
    if not sentence:
        break

    decrypted = caesar_decrypt(sentence, shift)
    texto = str(decrypted, "utf-8")
    print("Recebido (decifrado):", texto)

    if texto.lower() == "exit":
        break

    resposta = input("Servidor > ")
    encrypted = caesar_encrypt(bytes(resposta, "utf-8"), shift)
    connectionSocket.send(encrypted)

connectionSocket.close()