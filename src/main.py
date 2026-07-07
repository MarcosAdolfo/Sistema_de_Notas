import flet as ft
# Importa a função que contém toda a lógica da interface e estado da app.
from notas_app.ui.app import main as app_main

if __name__ == "__main__":
    # Inicia o runtime do Flet
    # O Flet executa app_main(page) automaticamente quando a conexão é estabelecida.
    ft.app(target=app_main)