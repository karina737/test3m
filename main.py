from db import main_db
import flet as ft


def main(page : ft.Page):
    page.title = 'Список покупок :'
    page.theme_mode = ft.ThemeMode.LIGHT
    shop_list= ft.Column(spacing=10)
    filter_type='all'
    
    def load_list():
        shop_list.controls.clear()
        for product_id, list_text, completed in main_db.get_tasks(filter_type):
            shop_list.controls.append(create_list(product_id=product_id, list_text=list_text, completed=completed))
        page.update()
        
        
        
    def toggle_task(product_id ,is_done):
        main_db.update_task(product_id, completed=int(is_done))
        load_list() 

    def create_list(product_id, list_text, completed):
        checkbox = ft.Checkbox(
            value=bool(completed),
            on_change=lambda e: toggle_task(product_id, e.control.value),
        )

        def delete_item(e):
            main_db.delete_task(product_id=product_id)
            load_list()

        delete_button = ft.IconButton(
            icon=ft.Icons.DELETE,
            icon_color=ft.Colors.RED,
            on_click=delete_item
        )

        text = ft.Text(value=list_text, expand=True)

        return ft.Row(
            controls=[checkbox, text, delete_button],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )
        
    
    def add_product(_):
        item_product=list_input.value
        if not item_product:
            return
        product_id=main_db.add_product(item_product)
        print (f' {item_product} куплено, id {product_id}')
        # shop_list.controls.append(create_list(product_id=product_id, list_text=item_product, completed=None))
        list_input.value= ''
        
        load_list()
        
    list_input= ft.TextField(label = 'Введите что нужно купить', on_submit=add_product, expand=True)
    list_input_button= ft.IconButton(icon=ft.Icons.ADD, icon_color=ft.Colors.RED,on_click=add_product )
    
    def set_filter(filter_value):
        nonlocal filter_type
        filter_type=filter_value
        load_list()
        
    filter_button=ft.Row([
        ft.ElevatedButton('Все покупки', on_click=lambda e: set_filter ('all'), icon= ft.Icons.LIST, icon_color=ft.Colors.YELLOW),
        ft.ElevatedButton('Купленные', on_click=lambda e: set_filter ('completed'), icon=ft.Icons.SHOPPING_BAG, icon_color=ft.Colors.BLUE),
        ft.ElevatedButton('Некупленные', on_click=lambda e: set_filter ('uncompleted'), icon=ft.Icons.LOCK, icon_color=ft.Colors.GREEN ),
    ], alignment= ft.MainAxisAlignment.SPACE_EVENLY)
    
    
       
    page.add(ft.Row([
        list_input, list_input_button]), filter_button, shop_list)
    load_list()        
        
        
if __name__== '__main__':
 main_db.init_db()
 ft.app(target=main)