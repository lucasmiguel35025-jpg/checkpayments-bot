
import os
import telebot

TOKEN = os.environ["BOT_TOKEN"]
SEU_ID = 7794272273

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(
    content_types=[
        "text", "photo", "video", "document",
        "audio", "voice", "sticker", "animation"
    ]
)
def receber_mensagem(message):
    if message.chat.type != "private":
        return

    try:
        bot.forward_message(
            chat_id=SEU_ID,
            from_chat_id=message.chat.id,
            message_id=message.message_id
        )

        bot.reply_to(
            message,
            "Sua mensagem foi recebida com sucesso!"
        )

    except Exception as erro:
        print("Erro:", erro)

print("Checkpayments Bot está online!")
bot.infinity_polling()
