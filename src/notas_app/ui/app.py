import flet as ft
# Importa funções de persistência (salvar/carregar) e a classe Note
from notas_app.services.storage import *
from notas_app.models.note import *


def main(page: ft.Page):
    # Carrega as notas do armazenamento persistente ao iniciar a app
    notes = load_notes()


    def listar():
         # Limpa todos os controles atuais da página para renderizar a lista do zero
        page.controls.clear()

        # Cria coluna vazia que será preenchida com cada nota
        lista_notas = ft.Column(spacing=10)  # spacing melhora a leitura

        # Percorre a lista local de notas para montar a UI
        for item in notes:
            # Cada nota vira uma Column com título, conteúdo, data e botão de excluir
            nota = ft.Column([
                ft.Text(item.get_title(), size=18, weight="bold"),
                ft.Text(item.get_content()),
                ft.Text(item.get_date(), size=12, italic=True),
                # Lambda usa binding por argumento default para capturar o ID correto no tempo de loop
                ft.Button("Del", on_click=lambda e, note_id=item.get_id(): delete(note_id))
            ])

            lista_notas.controls.append(nota)

       # Função interna para deletar uma nota específica 
        def delete(id):
            nonlocal notes  # 🗝️ Permite reatribuir à variável 'notes' de main()
        
            # Chama a função de storage que remove a nota e retorna a lista atualizada
            notes = delete_note(id,notes)
            listar()  # Reconstrói a UI com o novo estado


        # Botão principal para abrir a tela de criação
        botao_add = ft.Button("Nova Nota", on_click=lambda e: nova_nota())

        # Adiciona componentes à página e força sincronização com o cliente (desktop/browser)
        page.add(lista_notas, botao_add)
        page.update()
    

    def nova_nota():
         # Substitui a UI atual pelo formulário de criação
        page.controls.clear()

        campo_title = ft.TextField(label="Título")
        campo_content = ft.TextField(label="Anotações")

        # Função executada ao clicar em "Salvar"
        def salvar(e):
            # Cria instância do modelo com os valores dos campos e tag padrão
            nota = Note(campo_title.value,campo_content.value,['tag'])

            # Adiciona à lista local (ainda não persistido)
            notes.append(nota)
            # Persiste a lista completa no armazenamento definido
            save_notes(notes)

            # Volta para a tela de listagem com os dados atualizados
            listar()


        botao_salvar = ft.Button("Salvar", on_click=salvar)

        # Renderiza o formulário na página
        page.add(campo_title,
                 campo_content,
                 botao_salvar)
        
        page.update()


    page.title = "Notas"

    page.scroll = ft.ScrollMode.ADAPTIVE

    # Inicializa a tela principal ao carregar
    listar()
