import flet as ft
from service import card_controller


"""
Какая мысль. Написать два файла: один с отображением самого приложения, второй - сервер для работы с бд на fastAPI.
все функции внутри main имеют свои дубли с другим функционалом в другом файле. они будут отправлять запрос на апишку, 
получать ответ и обрабатывать


"""

def main(page: ft.Page):

    """
    Screen Settings: w=800, h=600
    """
    page.window.width = 800
    page.window.height = 600
    page.update()



    def add_card(e):
        if not txt_task.value:
            txt_task.error_text = "Please enter your task"
            page.update()
        else:
            task = txt_task.value
            card_controller.add_card(task)

    def delete_all_cards(e):
        page.controls = [
            control for control in page.controls
            if not isinstance(control, ft.Card)  # или другое условие
        ]
        page.update()

    def show_cards(page: ft.Page):
        tasks = card_controller.get_tasks()
        for i in tasks:
            page.add(
                ft.Card(
                    content=ft.Container(
                        content=ft.Row(
                            [
                                ft.Column([ft.Text(f"HI, {i}")]),
                                ft.Row([
                                    ft.ElevatedButton("🗑️", on_click=delete_card),
                                    ft.ElevatedButton("📝", on_click=edit_card)], spacing=10)
                            ],
                            alignment="spaceBetween",
                        ),
                        width=800,
                        padding=10,
                    ),
                    shadow_color=ft.Colors.ON_SURFACE_VARIANT,
                )
            )
            page.update()

    def delete_card(e):
        ...

    def edit_card(e):
        ...

    txt_task = ft.TextField(label="Your task", width=page.window.width-100)
    page.add(ft.Row([txt_task, ft.ElevatedButton("Add", on_click=add_card)], alignment="spaceBetween"))
    card_controller.show_cards(page)
    page.add(ft.ElevatedButton("Delete ALL", on_click=delete_all_cards))


ft.app(target=main)
