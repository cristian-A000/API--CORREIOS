import flet as ft
import requests

def main(page: ft.Page):
    page.title = "API-CLIMA"
    
    
    def buscar_clima(e):
     API_KEY = "b04817ba1cb627ad93f19e1bb35f21ec" 
     
     print("Status", response.status_code) 
     print("Resposta", response.text) 
     clima = campo_de_busca.value.strip()

     if not clima:
            resultado_temperatura.value = "CEP Inválido!"
            page.update()
            return

     page.update()
     
     def thread_func():
      try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={API_KEY}&lang=pt_br" 
        response = requests.get(url) 
                
        if response.status_code == 200: 
                dados = response.json()
                if 'erro' in dados:
                    resultado_temperatura.value = "" 
                    resultado_umidade.value = "" 
                    resultado_vento.value = "" 
                else:
                  resultado_temperatura.value = f"{dados["main"]["temp"] - 273.15} °C"
                  resultado_umidade.value = f"{dados["main"]["humidity"]}"
                  resultado_vento= f"{dados["wind"]["speed"]}"  
        else: 
                return None
      except:
                card.visible = False
                mensagem.value = "Erro de conexão."
                mensagem.color = ft.Colors.RED
      finally:
                loading.visible = False
                page.update()

     threading.Thread(target=thread_func).start()
    
    
    campo_de_busca = ft.TextField(label= "Digite o Nome de uma cidade")
    ft.IconButton(ft.Icons.SEARCH, on_click=buscar_clima)
    resultado_temperatura =  ft.TextField(label="Temperatura", read_only=True, border=ft.InputBorder.NONE)
    resultado_umidade =  ft.TextField(label="Umidade", read_only=True, border=ft.InputBorder.NONE)
    resultado_vento = ft.TextField(label="Velocide do vento ", read_only=True, border=ft.InputBorder.NONE)
    



ft.app(main)
