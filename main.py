from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import ContextTypes,Application,CommandHandler, InlineQueryHandler,CallbackQueryHandler
from queing import qing
from keys import TOKEN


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

async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Whats good my nigga!!😎🤙🏿\nTell me what are you seeking??',reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(text='sources', callback_data='sources')], [InlineKeyboardButton(text='questions', callback_data='questions')]]))

async def qq(update:Update, context:ContextTypes.DEFAULT_TYPE):
    calling= update.callback_query.data
    await calling.answer()
    back= qing(calling)
    print(back)
    print(calling)
    await update.message.edit_text(text=back['text'], reply_markup=InlineKeyboardMarkup(back['inline']))

  
    
def main():
    app=Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler('start',start))
    app.add_handler(CallbackQueryHandler(qq))
    app.run_polling()

if __name__=='__main__':
    main()