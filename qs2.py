import requests


response = requests.get("https://randomuser.me/api/")
data = response.json()


usuario = data['results'][0]
nome = f"{usuario['name']['first']} {usuario['name']['last']}"
email = usuario['email']
pais = usuario['location']['country']


print(f"Nome: {nome}")
print(f"Email: {email}")
print(f"País: {pais}")
