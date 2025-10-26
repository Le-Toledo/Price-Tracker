# 🏷️ Price Tracker Profissional

Um rastreador de preços em Python que monitora produtos na Amazon Brasil, registra histórico em CSV e alerta quando o preço atinge valor desejado.

## Funcionalidades
- Captura título e preço do produto
- Salva histórico em `data/prices.csv`
- Compara preço atual com preço desejado e gera alerta
- Agendamento automático com execução periódica

## Tecnologias
- Python 3
- Requests
- BeautifulSoup4
- Schedule
- CSV para armazenamento

## Como usar
1. Clone o projeto:
```bash
git clone https://github.com/Le-Toledo/price-tracker
cd price-tracker
