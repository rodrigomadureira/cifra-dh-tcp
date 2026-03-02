# N1 - Cifra de César + Diffie-Hellman (TCP)

## Como rodar (mesmo PC)
### Server (Bob)
python Simple_tcpServer.py

### Client (Alice)
python Simple_tcpClient.py

## Wireshark
Capture: Npcap Loopback Adapter  
Filtro: tcp.port == 12500

## O que foi implementado
- Cifra de César autoral (sem libs prontas)
- Diffie-Hellman para troca de chave (chave vira shift da César)