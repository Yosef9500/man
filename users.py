

class User:
    def __init__(self,id:int, fullname:str,username:str,items:list):
        self.id=id
        self.fullname=fullname
        self.username=username
        self.choices={
            'need':None,
            'mood':None,
            'sub':None,
            'item':None,
            'subitem':None,
            'year':None
        }
        self.mood= 'qqing'
        self.items=items
usersDict= {}
