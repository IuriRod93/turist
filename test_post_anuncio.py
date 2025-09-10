import requests

url = "http://127.0.0.1:8000/api/v1/anuncios/"
data = {
    "quarto": "Copacabana Palace",
    "valor": "800",
    "descricao": "Melhor do Rio!",
    "nota": "8",
    "localidade": "Copacabana",
    "tipos": '["hospedagem"]',
    "beneficios": "Café da manhã,ar-condicionado,serviço de quarto,piscina,estacionamento",
    "link_contato": "21981958112"
}
response = requests.post(url, data=data)
print(response.status_code)
print(response.text)
