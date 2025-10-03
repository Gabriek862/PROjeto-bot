from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
from handlers import handle_start, handle_product_selection, handle_payment

def main():
    # Substitua 'YOUR_TOKEN' pelo token do seu bot
    updater = Updater("YOUR_TOKEN", use_context=True)

    # Obtenha o dispatcher para registrar os manipuladores
    dp = updater.dispatcher

    # Registre os manipuladores de comandos e mensagens
    dp.add_handler(CommandHandler("start", handle_start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_product_selection))
    dp.add_handler(MessageHandler(Filters.regex('^Pagar'), handle_payment))

    # Inicie o bot
    updater.start_polling()

    # Execute o bot até que você pressione Ctrl-C
    updater.idle()

if __name__ == '__main__':
    main()