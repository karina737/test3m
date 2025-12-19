
CREATE_LIST="""
    CREATE TABLE IF NOT EXISTS shop_list(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        list TEXT NOT NULL,
        completed INTEGER NOT NULL DEFAULT 0
        );
        """
        
INSERT_LIST= 'INSERT INTO shop_list (list) VALUES (?)'

SELECT_LIST = "SELECT id, list, completed FROM shop_list"

SELECT_LIST_UNCOMPLETED = "SELECT id, list, completed FROM shop_list WHERE completed = 0 "
SELECT_LIST_COMPLETED = "SELECT id, list, completed FROM shop_list WHERE completed = 1 "

UPDATE_LIST = "UPDATE shop_list SET list = ? WHERE id = ?"

DELETE_LIST = 'DELETE FROM shop_list WHERE id = ?'
DELETE_LIST_COMPLEDED='DELETE FROM shop_list WHERE completed = 1'
