import flet as ft
import requests
import threading

def main(page: ft.Page):
    page.title = "API - Clima"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    

    API_KEY = "b04817ba1cb627ad93f19e1bb35f21ec"

    campo_de_busca = ft.TextField(
        label="Cidade",
        width=250,
        text_align=ft.TextAlign.CENTER,
        prefix_icon=ft.Icons.LOCATION_CITY
    )

    icone_busca = ft.IconButton(
        icon=ft.Icons.SEARCH,
        icon_color=ft.Colors.BLUE_700,
        on_click=lambda e: buscar_clima()
    )

    resultado_icon = ft.Icon(name=ft.Icons.WB_SUNNY, color=ft.Colors.AMBER_400, size=80)
    resultado_temperatura = ft.Text("0 °C", size=26, weight=ft.FontWeight.BOLD, color = ft.Colors.BLACK)
    resultado_umidade = ft.Text("Umidade: 0 %", size=18, color = ft.Colors.BLACK)
    resultado_vento = ft.Text("Vento: 0 km/h", size=18, color = ft.Colors.BLACK)
    mensagem = ft.Text("", color=ft.Colors.RED_600)

    card = ft.Container(
        content=ft.Column(
            controls=[
                resultado_icon,
                resultado_temperatura,
                ft.Row(
                    controls=[resultado_umidade, resultado_vento],
                    alignment=ft.MainAxisAlignment.CENTER
                )
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
        ),
        padding=30,
        bgcolor=ft.Colors.BLUE_GREY_100,
        border_radius=12,
        width=400,
        visible=False,
    )

    loading = ft.ProgressRing(visible=False)

    def buscar_clima():
        cidade = campo_de_busca.value.strip()
        if not cidade:
            mensagem.value = "Digite o nome de uma cidade!"
            card.visible = False
            page.update()
            return

        mensagem.value = ""
        loading.visible = True
        card.visible = False
        page.update()

        def thread_func():
            try:
                url = f"https://api.openweathermap.org/data/2.5/weather?q={cidade}&appid={API_KEY}&lang=pt_br"
                response = requests.get(url)

                if response.status_code == 200:
                    dados = response.json()
                    temp_celsius = dados["main"]["temp"] - 273.15
                    umidade = dados["main"]["humidity"]
                    vento = dados["wind"]["speed"]
                    clima = dados["weather"][0]["main"].lower()

                    if "cloud" in clima:
                        resultado_icon.name = ft.Icons.CLOUD
                        resultado_icon.color = ft.Colors.GREY_600
                    elif "rain" in clima:
                        resultado_icon.name = ft.Icons.BEACH_ACCESS
                        resultado_icon.color = ft.Colors.BLUE_400
                    elif "clear" in clima:
                        resultado_icon.name = ft.Icons.WB_SUNNY
                        resultado_icon.color = ft.Colors.AMBER_400
                    else:
                        resultado_icon.name = ft.Icons.WB_CLOUDY
                        resultado_icon.color = ft.Colors.BLUE_GREY_400

                    resultado_temperatura.value = f"{temp_celsius:.1f} °C"
                    resultado_umidade.value = f"Umidade: {umidade} %"
                    resultado_vento.value = f"Vento: {vento} km/h"
                    card.visible = True

                else:
                    mensagem.value = "Cidade não encontrada."
                    card.visible = False

            except Exception:
                mensagem.value = "Erro de conexão. Tente novamente."
                card.visible = False

            finally:
                loading.visible = False
                page.update()

        threading.Thread(target=thread_func).start()

    page.add(
        ft.Column(
            controls=[
                ft.Row(
                    controls=[campo_de_busca, icone_busca],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                ft.Divider(),
                loading,
                card,
                mensagem,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        )
    )

ft.app(main)
