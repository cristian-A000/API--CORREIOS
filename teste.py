import requests



def busca_clima(cidade):
    API_KEY = "b04817ba1cb627ad93f19e1bb35f21ec"
    url = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={API_KEY}&lang=pt_br"
    response = requests.get(url)
    
    print("Status", response.status_code)
    print("Resposta", response.text)
    
    
    if response.status_code == 200:
        dados = response.json()
        return dados
    else:
        return None


print(busca_clima("São Paulo"))

