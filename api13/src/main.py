import flet as ft
import requests
import threading

def main(page: ft.Page):
    page.title = "Consultas CEP"


    loading = ft.ProgressRing(visible=False)

   
    def buscar_cep(e):
        cep = busca.value.strip()

        if not cep:
            resultado_logradouro.value = "CEP Inválido!"
            page.update()
            return

        loading.visible = True
        page.update()

        def thread_func():
            try:
                url = f"https://viacep.com.br/ws/{cep}/json/"
                response = requests.get(url)

                if response.status_code == 200:
                    dados = response.json()
                    if "erro" in dados:
                        resultado_logradouro.value = ""
                        resultado_bairro.value = ""
                        resultado_localidade.value = ""
                        resultado_estado.value = ""
                        resultado_ddd.value = ""
                        card.visible = False
                        mensagem.value = "CEP não encontrado."
                        mensagem.color = ft.Colors.RED
                    else:
                        resultado_logradouro.value = dados["logradouro"]
                        resultado_bairro.value = dados["bairro"]
                        resultado_localidade.value = dados["localidade"]
                        resultado_estado.value = dados["uf"]
                        resultado_ddd.value = dados["ddd"]
                        card.visible = True
                        mensagem.value = ""
                else:
                    card.visible = False
                    mensagem.value = "Erro na consulta."
                    mensagem.color = ft.Colors.RED
            except:
                card.visible = False
                mensagem.value = "Erro de conexão."
                mensagem.color = ft.Colors.RED
            finally:
                loading.visible = False
                page.update()

        threading.Thread(target=thread_func).start()

   
    def limpar(e):
        busca.value = ""
        resultado_logradouro.value = ""
        resultado_bairro.value = ""
        resultado_localidade.value = ""
        resultado_estado.value = ""
        resultado_ddd.value = ""
        card.visible = False
        mensagem.value = ""
        page.update()

 
    def copiar_endereco(e):
        endereco = f"{resultado_logradouro.value}, {resultado_bairro.value}, {resultado_localidade.value} - {resultado_estado.value}"
        page.set_clipboard(endereco)


    def formatar_cep(e):
        texto = busca.value.replace("-", "")  
        if len(texto) > 5:
            texto = texto[:5] + "-" + texto[5:8]
        busca.value = texto
        page.update()

    
    page.appbar = ft.AppBar(
        leading=ft.Icon(ft.Icons.MARKUNREAD, color=ft.Colors.WHITE),
        title=ft.Text("Consulta de CEP", color=ft.Colors.WHITE, weight=ft.FontWeight.BOLD),
        center_title=False,
        bgcolor=ft.Colors.YELLOW,
    )

    busca = ft.TextField(label="Digite o CEP...", keyboard_type=ft.KeyboardType.NUMBER, max_length=9, on_change=formatar_cep)
    botão_lupa = ft.IconButton(ft.Icons.SEARCH, on_click=buscar_cep)
    loading.visible = False
    linha_busca = ft.Row([busca, botão_lupa, loading], alignment=ft.MainAxisAlignment.CENTER)

   
    mensagem = ft.Text(value="", color=ft.Colors.RED)

    resultado_logradouro = ft.TextField(label="Logradouro", read_only=True, border=ft.InputBorder.NONE)
    resultado_bairro = ft.TextField(label="Bairro", read_only=True, border=ft.InputBorder.NONE)
    resultado_localidade = ft.TextField(label="Localidade", read_only=True, border=ft.InputBorder.NONE)
    resultado_estado = ft.TextField(label="Estado", read_only=True, border=ft.InputBorder.NONE)
    resultado_ddd = ft.TextField(label="DDD", read_only=True, border=ft.InputBorder.NONE)

    card = ft.Card(
        visible=False,  
        content=ft.Container(
            content=ft.Column(
                [
                    ft.Text("Resultado de busca", size=20, weight=ft.FontWeight.BOLD),
                    resultado_logradouro,
                    resultado_bairro,
                    resultado_localidade,
                    resultado_estado,
                    resultado_ddd,
                    ft.Row([
                        ft.ElevatedButton("Limpar", on_click=limpar),
                        ft.ElevatedButton("Copiar Endereço", on_click=copiar_endereco),
                    ], spacing=10)
                ],
                spacing=8,
                width=350,
                alignment=ft.MainAxisAlignment.START,
            ),
            padding=15,
            border_radius=10,
        )
    )

    page.add(
        ft.Column(
            controls=[linha_busca, mensagem, card],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        )
    )

ft.app(target=main)
