import flet as ft
from datetime import datetime

def main(page : ft.Page):
    page.title= "Мое первое приложение"
    greeting_text= ft.Text(value= 'Hello world!', color= ft.Colors.GREEN)
    button_name=ft.Text(value = "Изменение темы :")
    page.theme_mode = ft.ThemeMode.LIGHT
    theme_status= ft.Text(value= 'Светлая')
    greeting_history=[]
    greeting_history = greeting_history[-5:]
    history_text=ft.Text(value ='История приветствий :')
    fav_title=ft.Text(value='Добавить в избранное:')
    fav_list=[]
    last_name = {"value": None}

    
    # greeting_text.value= 'Привет'
    # greeting_text.color= ft.Colors.GREEN

    def on_button_click(_):
        # print(name_input.value)
        name=name_input.value.strip()

        timestamp=datetime.now().strftime("%Y:%m:%d - %H:%M:%S")

        if name:
            greeting_text.value = f' {timestamp} - Hello {name}'
            greeting_text.color=None
            name_input.value=None
            last_name["value"] = name
            

            greeting_history.append(f' {timestamp} - {name}')
            greeting_history[:] = greeting_history[-5:]

            print(greeting_history)
            history_text.value='История приветсвий : \n' + '\n'.join(greeting_history)
              
        else:
            greeting_text.value= 'Введите корректное имя'
            greeting_text.color=ft.Colors.RED

        page.update()

    def button_sun(_):
        if page.theme_mode == ft.ThemeMode.LIGHT :
           page.theme_mode = ft.ThemeMode.DARK
           theme_status.value= "Темная"
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
            theme_status.value= "Светлая"

        page.update()

    name_input= ft.TextField(label ='Введите имя', on_submit= on_button_click, expand=True)

    button_text=ft.TextButton(text='send',on_click=on_button_click)
    button_elevated=ft.ElevatedButton(text='send',on_click=on_button_click)
    button_icon_send=ft.IconButton(ft.Icons.SEND, on_click=on_button_click)
    button_icon_sun=ft.IconButton(ft.Icons.BRIGHTNESS_7, on_click=button_sun)

    def clear_history(_):
        print(greeting_history)
        greeting_history.clear()
        history_text.value = 'История приветствий :'
        page.update()
        print(greeting_history)
    clear_button=ft.IconButton(icon=ft.Icons.DELETE, on_click=clear_history)
    
        
    
    def fav_name(_):
        name=last_name['value']
        if name:
            fav_list.append(name)
            fav_title.value = "Избранные имена:\n" + "\n".join(fav_list)
            page.update()

    button_fav=ft.IconButton(icon=ft.Icons.FAVORITE, on_click=fav_name)

    
    view_greeting_text=ft.Row([greeting_text],alignment=ft.MainAxisAlignment.CENTER)
    page.add(view_greeting_text, ft.Row([name_input, button_elevated, clear_button]), history_text,(
    ft.Row([fav_title, button_fav], alignment=ft.MainAxisAlignment.END)))
    # page.add(ft.Row([button_icon_sun,button_name ,theme_status]))

ft.app(target=main)