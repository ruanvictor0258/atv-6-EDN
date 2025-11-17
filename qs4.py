import requests


moeda = input("Digite o código da moeda (ex: USD, EUR, GBP): ").upper()


url = f"https://economia.awesomeapi.com.br/json/last/{moeda}-BRL"


response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    chave = f"{moeda}BRL"

    if chave in data:
        cotacao = data[chave]
        print(f"Cotação da {moeda} em relação ao BRL:")
        print(f"Valor atual: R$ {cotacao['bid']}")
        print(f"Máximo do dia: R$ {cotacao['high']}")
        print(f"Mínimo do dia: R$ {cotacao['low']}")
        print(f"Data/Hora da última atualização: {cotacao['create_date']}")
    else:
        print("Moeda inválida ou não disponível.")
else:
    print("Erro ao consultar a API. Tente novamente.")
