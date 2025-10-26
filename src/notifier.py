def check_price_drop(current_price, target_price):
    if current_price <= target_price:
        print(f"📉 O preço caiu! Está em R${current_price:.2f}")
        return True
    else:
        print(f"💰 Preço atual R${current_price:.2f} ainda acima do desejado.")
        return False
