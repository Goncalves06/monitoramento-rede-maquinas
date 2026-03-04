MONITORAMENTO DE REDE - MÁQUINAS

Descrição:
Sistema de monitoramento de máquinas em rede local desenvolvido em Python.

O sistema realiza:

- Verificação de disponibilidade via Ping (ICMP)
- Verificação de portas TCP
- Geração automática de relatório em HTML
- Exibição de status ONLINE / OFFLINE
- Exibição do tempo de execução do monitoramento


====================================================
TECNOLOGIAS UTILIZADAS
====================================================

- Python 3
- Biblioteca ping3
- Socket (biblioteca nativa do Python)
- HTML para geração do relatório


====================================================
ESTRUTURA DO PROJETO
====================================================

monitoramento-rede-maquinas/

│
├── monitor.py
├── relatorio.html
├── requirements.txt (opcional)
└── README.txt


====================================================
COMO EXECUTAR O PROJETO
====================================================

1) Clonar o repositório:

git clone SEU_LINK_AQUI
cd monitoramento-rede-maquinas


2) Criar ambiente virtual:

python -m venv venv


3) Ativar ambiente virtual (Windows):

venv\Scripts\activate


4) Instalar dependência:

pip install ping3

ou

pip install -r requirements.txt


5) Executar o monitoramento:

python monitor.py


====================================================
SAÍDA DO SISTEMA
====================================================

Após a execução será gerado o arquivo:

relatorio.html

O relatório contém:

- Nome da máquina
- Endereço IP
- Status (ONLINE / OFFLINE)
- Portas abertas detectadas
- Tempo monitorado
- Data e hora da execução


====================================================
FUNCIONAMENTO TÉCNICO
====================================================

O sistema realiza:

1) Ping ICMP para verificar disponibilidade do host.
2) Teste de conexão TCP nas portas configuradas.
3) Registro das informações coletadas.
4) Geração automática de relatório HTML estilizado.


====================================================
PORTAS TESTADAS POR PADRÃO
====================================================

- 80  (HTTP)
- 443 (HTTPS)
- 22  (SSH)
- 3389 (RDP)


====================================================
OBJETIVO DO PROJETO
====================================================

Projeto voltado para aprendizado em:

- Redes de Computadores
- Monitoramento de infraestrutura
- Automação com Python
- Geração automatizada de relatórios

Pode ser evoluído para:

- Monitoramento contínuo
- Logs em arquivo .log
- Histórico de uptime
- Sistema de alertas
- Dashboard web


Autor: Lucas Gonçalves
