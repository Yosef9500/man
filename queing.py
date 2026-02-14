from telegram import TextQuote, Update, InlineKeyboardButton
from telegram.ext import CallbackQueryHandler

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

def qing(call:str)->dict:
    if call == 'sources':
        return {'text':'hmm..\nNow I need you to choose theo📚 or practical🤓',
                'inline':[[InlineKeyboardButton(text='Theoretical📚',callback_data='theo')],
                          [InlineKeyboardButton(text='Practical🧪',callback_data='prac')]]}
        
    elif call == 'theo' or 'prac':
        return {'text':'Now choose the subject boss :3',
                'inline':subsKeys}