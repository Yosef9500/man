from telegram import Update,InlineKeyboardButton,InlineKeyboardMarkup
from telegram.ext import ContextTypes,Application,CommandHandler, InlineQueryHandler,CallbackQueryHandler
from queing import qing
from keys import TOKEN
import users



async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
    usser=update.effective_user
    theUser=users.User(
        usser.id,usser.full_name,usser.username,[]
    )
    users.usersDict[theUser.id]=theUser
    await update.message.reply_text('Whats good my nigga!!😎🤙🏿\nTell me what are you seeking??',reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(text='sources', callback_data='sources')], [InlineKeyboardButton(text='questions', callback_data='questions')]]))

async def qq(update:Update, context:ContextTypes.DEFAULT_TYPE):
    calling= update.callback_query
    theid=update.effective_user.id 
    back= qing(calling.data,theid)
    if users.usersDict[theid].mood=='forwarding':
        print(back)
        print('yeahhhh')
        await update.effective_chat.forward_messages_from(-1003881509150,back['mid'])
        await calling.answer()
        await update.effective_chat.send_message('yeah man')
    
    await calling.answer()
    await calling.edit_message_text(text=back['text'], reply_markup=InlineKeyboardMarkup(back['inline']))

  
    
def main():
    app=Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler('start',start))
    app.add_handler(CallbackQueryHandler(qq))
    app.run_polling()

if __name__=='__main__':
    main()