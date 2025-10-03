def handle_start(update, context):
    context.bot.send_message(chat_id=update.effective_chat.id, text="Bem-vindo ao Bot de Vendas! Escolha um produto para começar.")

def handle_product_selection(update, context):
    product_list = get_product_list()
    context.bot.send_message(chat_id=update.effective_chat.id, text="Produtos disponíveis:\n" + "\n".join(product_list))

def handle_payment(update, context):
    product_id = context.user_data.get('selected_product')
    if product_id:
        payment_link = initiate_payment(product_id)
        context.bot.send_message(chat_id=update.effective_chat.id, text=f"Para pagar pelo produto, clique aqui: {payment_link}")
    else:
        context.bot.send_message(chat_id=update.effective_chat.id, text="Por favor, selecione um produto primeiro.")