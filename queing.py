from telegram import TextQuote, Update, InlineKeyboardButton
from telegram.ext import CallbackQueryHandler


def qing(call:str)->dict:
    if call == 'sources':
        return {'text':'hmm..\nNow I need you to choose theo📚 or practical🤓',
                'inline':[[InlineKeyboardButton(text='Theoretical📚',callback_data='theo')],
                          InlineKeyboardButton(text='Practical🧪',callback_data='prac')]}