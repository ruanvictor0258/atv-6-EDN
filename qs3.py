import requests


cep = input("Digite o CEP (somente números): ")

response = requests.get(f"https://viacep.com.br/ws/{cep}/json/")


if response.status_code == 200:
    data = response.json()
    if "erro" in data:
        print("CEP não encontrado.")
    else:
        print(f"Logradouro: {data['logradouro']}")
        print(f"Bairro: {data['bairro']}")
        print(f"Cidade: {data['localidade']}")
        print(f"Estado: {data['uf']}")
else:
    print("Erro ao consultar a API. Tente novamente.")
