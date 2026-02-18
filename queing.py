from telegram import TextQuote, Update, InlineKeyboardButton
from telegram.ext import CallbackQueryHandler
import mysql.connector
from data import searching
import users
subsList=[
'medicine'
,'surgery'
,'fish'
,'clinical'
,'obstetric'
,'milk'
,'hygiene'
,'salt fish'
,'diagnosis']


subsKeys =[[InlineKeyboardButton(text=x,callback_data=x) for x in subsList[:3]],
           [InlineKeyboardButton(text=z,callback_data=z) for z in subsList[3:6]],
           [InlineKeyboardButton(text=y,callback_data=y) for y in subsList[6:]]
           ]

def qing(call:str,id)->dict:
    print(users.usersDict[id].choices)
    if call == ('sources' or 'questions'):
        return {'text':'hmm..\nNow I need you to choose theo📚 or practical🤓',
                'inline':[[InlineKeyboardButton(text='Theoretical📚',callback_data='theo')],
                          [InlineKeyboardButton(text='Practical🧪',callback_data='prac')]]}
        
    elif call == ('theo' or 'prac'):
        users.usersDict[id].choices['mood']=call
        return {'text':'Now choose the subject boss :3',
                'inline':subsKeys}
    
    elif call in subsList and users.usersDict[id].choices['mood']=='prac' :
        items = searching('theo','prac',f'sub = \'{call}\'')
        users.usersDict[id].choices['sub']=call
        return {'text':'Now chooose the lecture you want my nigga!!',
                'inline':[[InlineKeyboardButton(text=x,callback_data=x)] for x in items]}
    elif call in subsList and users.usersDict[id].choices['mood']=='theo' :
        items = searching('theo','item',f'sub = \'{call}\'')
        users.usersDict[id].choices['items']=items
        
        users.usersDict[id].choices['sub']=call
        return {'text':'Now chooose the lecture you want my nigga!!',
                'inline':[[InlineKeyboardButton(text=x,callback_data=x)] for x in items]}
    
    elif call in  users.usersDict[id].choices['items'] and users.usersDict[id].choices['mood'] =='theo':
        users.usersDict[id].choices['item']= call
        items=searching('theo','nature',f'sub = \'{users.usersDict[id].choices['sub']}\'')
        users.usersDict[id].choices['subitems']=items
        return {
            'text':'yeah man choose what you want!!',
            'inline':[[InlineKeyboardButton(text=x,callback_data=x)] for x in items]+[[InlineKeyboardButton(text='ALL', callback_data='all')]]
        }
        
    elif call in users.usersDict[id].choices['subitems']:
        mid = searching(users.usersDict[id].choices['mood'],'mid',f'sub= \'{users.usersDict[id].choices['sub']}\' and item =\'{users.usersDict[id].choices['item']}\' and nature = \'{call}\'')
        map(int, mid)
        print(mid, call)
        users.usersDict[id].mood = 'forwarding'
        return{'text':'here you go boss!! ENJOY!!',
               'inline':[[InlineKeyboardButton(text='67',callback_data='67')]],
               'mid':mid}
    elif call == 'all':
        mid = searching(users.usersDict[id].choices['mood'],'mid',f'sub= \'{users.usersDict[id].choices['sub']}\' and item =\'{users.usersDict[id].choices['item']}\'')
        map(int, mid)
        print(mid)
        mid.sort()
        users.usersDict[id].mood = 'forwarding'
        return{'text':'here you go boss!! ENJOY!!',
               'inline':[[InlineKeyboardButton(text='67',callback_data='67')]],
               'mid':mid}