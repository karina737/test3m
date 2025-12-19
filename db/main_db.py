import sqlite3
from config import path_db
from db import queries

def init_db():
    conn = sqlite3.connect(path_db)
    cursor= conn.cursor()
    cursor.execute(queries.CREATE_LIST)
    print('База подключена')
    conn.commit()
    conn.close()
    
def add_product(list_text):
   conn = sqlite3.connect(path_db)
   cursor= conn.cursor()
   cursor.execute(queries.INSERT_LIST, (list_text ,))
   conn.commit()
   product_id=cursor.lastrowid
   conn.close()
   return product_id

def get_tasks(filter_type=None):
   conn = sqlite3.connect(path_db)
   cursor= conn.cursor()
   if filter_type == 'completed':
      cursor.execute(queries.SELECT_LIST_COMPLETED)
   elif filter_type == 'uncompleted':
      cursor.execute(queries.SELECT_LIST_UNCOMPLETED)
   else:
      cursor.execute(queries.SELECT_LIST)
   shop_list=cursor.fetchall()
   conn.close()
   return shop_list

def update_task(product_id, new_list=None, completed=None):
   conn = sqlite3.connect(path_db)
   cursor= conn.cursor()
   if new_list is not None:
       cursor.execute(queries.UPDATE_LIST, (new_list, product_id))
   if completed is not None:
       cursor.execute('UPDATE shop_list SET completed = ? WHERE id =? ', (completed, product_id))
   conn.commit()
   conn.close()

def delete_task(product_id = None, completed = None):
   conn = sqlite3.connect(path_db)
   cursor= conn.cursor()
   if product_id is not None:
      cursor.execute(queries.DELETE_LIST, (product_id , ))
   if completed == 1:
      cursor.execute(queries.DELETE_LIST_COMPLEDED)
   conn.commit()
   conn.close()