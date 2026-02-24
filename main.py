import flet as ft

def main(page: ft.Page):
    page.title = "NoteApp"
    
    sidebar = ft.Container(
        width=250,
        bgcolor=ft.Colors.BLUE_GREY_100,
        content=ft.Text("Note Salvate"),
        visible=True,
    )  

    def toggle_sidebar(e):
        sidebar.visible = not sidebar.visible
        page.update()

    page.appbar = ft.AppBar(
        title=ft.Text("NoteAPP"),
        leading=ft.IconButton(
            ft.Icons.MENU,
            on_click=toggle_sidebar
        )
    )  
        

    main_content = ft.Container(
        expand=True,
        content=ft.Text("Area note")
    )

    page.add(
        ft.Row([
            sidebar,
            main_content
        ], expand=True)
    )


ft.app(target=main)