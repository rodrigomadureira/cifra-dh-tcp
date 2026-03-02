from socket import *
import time

# =====================
# Cifra de César
# =====================
def caesar_encrypt(data, shift):
    return bytes((b + shift) % 256 for b in data)

def caesar_decrypt(data, shift):
    return bytes((b - shift) % 256 for b in data)

def gerar_shift(shared):
    return (shared % 255) + 1


serverName = "127.0.0.1"
serverPort = 12500

clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((serverName,serverPort))

# --- Diffie-Hellman ---
dados = str(clientSocket.recv(65000),"utf-8")
p, g = map(int, dados.split(","))

a = int(time.time()*1000) % (p-2) + 1
A = pow(g, a, p)

clientSocket.send(bytes(str(A),"utf-8"))

B = int(str(clientSocket.recv(65000),"utf-8"))

shared = pow(B, a, p)
shift = gerar_shift(shared)

print("Shift gerado:", shift)

# --- Comunicação ---
while True:
    sentence = input("Cliente > ")

    encrypted = caesar_encrypt(bytes(sentence, "utf-8"), shift)
    clientSocket.send(encrypted)

    if sentence.lower() == "exit":
        break

    resposta = clientSocket.recv(65000)
    decrypted = caesar_decrypt(resposta, shift)

    print("Servidor respondeu:", str(decrypted,"utf-8"))

clientSocket.close()