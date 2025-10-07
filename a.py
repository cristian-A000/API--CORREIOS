import flet as ft
from bd_tarefas import BD_tarefas
from custom_controls_tarefas import Tarefa

def main(page: ft.Page):
    page.title = "Minha Lista de Tarefas - SPA com Banco"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = "auto"

    db = BD_tarefas()
    tarefas = []
    lv = ft.ListView(expand=True)
    tfr = ft.Text("0 Tarefas Restantes")

    # ---------------- FUNÇÕES ----------------

    def atualizar_contador():
        ativas = sum(1 for t in tarefas if not t.checkbox.value)
        tfr.value = f"{ativas} Tarefas Restantes"
        page.update()

    def carregar_tarefas():
        lv.controls.clear()
        tarefas.clear()
        for id, descricao, categoria, concluida in db.listar():
            t = Tarefa(
                texto=f"{descricao} [{categoria}]",
                remover_tarefa=remover_tarefa,
                atualizar_contador=atualizar_status
            )
            # adiciona id para atualizar/remover no banco
            t.id = id
            t.checkbox.value = bool(concluida)
            if t.checkbox.value:
                t.task_text.text_decoration = ft.TextDecoration.LINE_THROUGH
                t.task_text.color = ft.Colors.GREY
            tarefas.append(t)
            lv.controls.append(t)
        atualizar_contador()
        page.update()

    def adicionar_tarefa(e):
        if _input.value.strip() == "" or categoria_input.value is None:
            _input.error_text = "Digite uma tarefa válida!"
            page.update()
            return
        _input.error_text = None

        id_novo = db.adicionar(_input.value.strip(), categoria_input.value)
        _input.value = ""
        categoria_input.value = None
        carregar_tarefas()

    def remover_tarefa(tarefa):
        db.remover(tarefa.id)
        carregar_tarefas()

    def atualizar_status(tarefa):
        db.atualizar_status(tarefa.id, 1 if tarefa.checkbox.value else 0)
        carregar_tarefas()

    def aplicar_filtro(e):
        filtro = e.control.text
        for t in tarefas:
            if filtro == "Todas":
                t.visible = True
            elif filtro == "Ativas":
                t.visible = not t.checkbox.value
            elif filtro == "Concluídas":
                t.visible = t.checkbox.value
        page.update()

    # ---------------- INTERFACE ----------------

    _input = ft.TextField(label="Digite uma nova tarefa", expand=True)

    categoria_input = ft.Dropdown(
        label="Categoria",
        options=[
            ft.dropdown.Option("Trabalho"),
            ft.dropdown.Option("Estudos"),
            ft.dropdown.Option("Pessoal"),
            ft.dropdown.Option("Mecânica"),
            ft.dropdown.Option("Outros")
        ],
        width=200
    )

    botao_add = ft.IconButton(icon=ft.Icons.ADD, on_click=adicionar_tarefa)

    linha1 = ft.Row([_input, categoria_input, botao_add])

    linha2 = ft.Row(
        [
            ft.TextButton("Todas", on_click=aplicar_filtro),
            ft.TextButton("Ativas", on_click=aplicar_filtro),
            ft.TextButton("Concluídas", on_click=aplicar_filtro),
            tfr
        ],
        alignment=ft.MainAxisAlignment.SPACE_AROUND
    )

    layout = ft.Column([linha1, ft.Divider(), lv, ft.Divider(), linha2], expand=True)
    page.add(layout)

    carregar_tarefas()  # carrega tarefas do banco ao iniciar

ft.app(main)