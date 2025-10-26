import requests
from bs4 import BeautifulSoup

def get_price(url):
    HEADERS = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
    }

    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        # Captura título do produto
        title_tag = soup.select_one("span#productTitle")
        title = title_tag.get_text(strip=True) if title_tag else "Título não encontrado"

        # Captura preço do produto
        price_tag = soup.select_one("span.a-price > span.a-offscreen")
        if price_tag:
            price_text = price_tag.get_text(strip=True)  # ex: 'R$100,00'
            price_number = float(price_text.replace("R$", "").replace(".", "").replace(",", "."))
        else:
            price_number = None

        return {"title": title, "price": price_number}

    except requests.exceptions.RequestException as e:
        print(f"Erro ao obter preço: {e}")
        return None
    except ValueError:
        print(f"Erro ao converter preço: {price_tag.get_text(strip=True) if price_tag else ''}")
        return None
