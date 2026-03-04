import socket
import time
from ping3 import ping
from datetime import datetime

# CONFIGURAÇÕES

MAQUINAS = [
    {"nome": "Roteador", "ip": "192.168.0.1"},
    {"nome": "Servidor Local", "ip": "192.168.0.10"},
    {"nome": "Impressora", "ip": "192.168.0.20"},
]

PORTAS = [80, 443, 22, 3389]
TIMEOUT_PORTA = 2

# FUNÇÕES

def verificar_ip(ip):
    resposta = ping(ip, timeout=2)
    return resposta is not None


def verificar_porta(ip, porta):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(TIMEOUT_PORTA)

    try:
        sock.connect((ip, porta))
        sock.close()
        return True
    except:
        return False


def formatar_tempo(segundos):
    horas = int(segundos // 3600)
    minutos = int((segundos % 3600) // 60)
    segundos = int(segundos % 60)
    return f"{horas}h {minutos}m {segundos}s"

#MONITORAMENTO

def monitorar():
    relatorio = []
    inicio_execucao = time.time()

    print("Iniciando monitoramento...\n")

    for maquina in MAQUINAS:
        nome = maquina["nome"]
        ip = maquina["ip"]

        print(f"Verificando {nome} ({ip})...")

        online = verificar_ip(ip)
        portas_abertas = []

        if online:
            for porta in PORTAS:
                if verificar_porta(ip, porta):
                    portas_abertas.append(porta)

        tempo_online = time.time() - inicio_execucao

        relatorio.append({
            "nome": nome,
            "ip": ip,
            "online": online,
            "portas": portas_abertas,
            "tempo_online": formatar_tempo(tempo_online)
        })

    gerar_html(relatorio)

# GERAR RELATÓRIO HTML

def gerar_html(dados):
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")

    html = f"""
    <html>
    <head>
        <title>Relatório de Monitoramento</title>
        <style>
            body {{ font-family: Arial; background: #f4f4f4; }}
            table {{ border-collapse: collapse; width: 100%; background: white; }}
            th, td {{ border: 1px solid #ddd; padding: 8px; text-align: center; }}
            th {{ background-color: #333; color: white; }}
            .online {{ color: green; font-weight: bold; }}
            .offline {{ color: red; font-weight: bold; }}
        </style>
    </head>
    <body>
        <h2>Relatório de Monitoramento de Rede</h2>
        <p>Gerado em: {data_atual}</p>

        <table>
            <tr>
                <th>Nome</th>
                <th>IP</th>
                <th>Status</th>
                <th>Portas Abertas</th>
                <th>Tempo Monitorado</th>
            </tr>
    """

    for maquina in dados:
        status = "ONLINE" if maquina["online"] else "OFFLINE"
        classe = "online" if maquina["online"] else "offline"
        portas = ", ".join(map(str, maquina["portas"])) if maquina["portas"] else "-"

        html += f"""
            <tr>
                <td>{maquina['nome']}</td>
                <td>{maquina['ip']}</td>
                <td class="{classe}">{status}</td>
                <td>{portas}</td>
                <td>{maquina['tempo_online']}</td>
            </tr>
        """

    html += """
        </table>
    </body>
    </html>
    """

    with open("relatorio.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("\nRelatório gerado com sucesso: relatorio.html")

# EXECUÇÃO

if __name__ == "__main__":
    monitorar()