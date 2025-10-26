import schedule
import time
from src.tracker import track_price

# Produto e preço desejado
url = "https://www.amazon.com.br/Creatina-Monohidratada-Creapure-Max-Titanium/dp/B0D2DS8QH6"
desired_price = 95.0  # defina o preço que deseja ser alertado

# Função de agendamento


def job():
    track_price(url, desired_price)


# Roda imediatamente
job()

# Agenda execução a cada 6 horas
schedule.every(6).hours.do(job)

print("Rastreador iniciado. Aguardando próxima execução...")

while True:
    schedule.run_pending()
    time.sleep(60)
