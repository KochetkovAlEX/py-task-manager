import flet as ft

__tasks = []





def add_card(task: str):
    __tasks.append(task)


def get_tasks():
    return __tasks