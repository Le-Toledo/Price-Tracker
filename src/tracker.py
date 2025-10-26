import csv
from datetime import datetime
from src.scraper import get_price

def track_price(url, desired_price):
    data = get_price(url)
    if data and data["price"] is not None:
        current_price = data["price"]
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Salva no CSV
        with open("data/prices.csv", mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow([timestamp, data["title"], current_price])

        print(f"Preço registrado: {data['title']} - R${current_price} em {timestamp}")

        # Checa se atingiu preço desejado
        if current_price <= desired_price:
            print("✅ Alerta: preço atingido ou abaixo do desejado!")
        else:
            print(f"💰 Preço atual R${current_price} ainda acima do desejado.")
    else:
        print("❌ Não foi possível obter o preço.")
