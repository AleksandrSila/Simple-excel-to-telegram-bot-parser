import telebot
import pandas as pd
bot = telebot.TeleBot("your_bot_api")

df = pd.read_excel(r"C:\Users...xlsx")

lot_number = df['№ п/п']

@bot.message_handler(commands=['start'])

def send_welcome(message):
    bot.send_message(message.chat.id,"Привет ✌️  " + "\n" + "Для получения информации о закупке введите номер лота."
                     + "\n" + 'Вводите только число, например - "1" ' + "\n" + 'Удачи!')

@bot.message_handler(content_types='text')
def message_reply(message):
    try:
        s = message.text
        r = int(s) - 1
        i = str(r)
        number = ''
        name = ''
        group = ''
        responsible = ''
        status = ''
        comment = ''
        for lot in lot_number:
            if i == str(int(lot)):
                number = df.loc[lot, '№ п/п']
                name = df.loc[lot, 'Предмет закупки']
                responsible = df.loc[lot, 'Текущий ответственный']
                status = df.loc[lot, 'Статус для ученых']
                comment = df.loc[lot, 'Срок поставки']
                group = df.loc[lot, 'Тех. Платформа']
                print(df.loc[lot, 'Тех. Платформа'])
        bot.send_message(message.chat.id, f'<b>Информация по Вашему запросу:</b> \n <b>№ Лота:</b> {number} \n '
                                          f'<b>Название Лота:</b> {name} \n <b>Тех.Платформа:</b> {group} \n <b>Статус:</b> {status} '
                                          f'\n <b>Ожидаемый срок поставки:</b> {comment} \n <b>Ответственный:</b> {responsible}', parse_mode="HTML")
    except TypeError:
        bot.send_message(message.chat.id,'Что-то пошло не так. Кажется, меня надо перезапустить. Напишите ...')
    except ValueError:
        bot.send_message(message.chat.id, 'Пожалуйста, вводите только цифры.')

bot.polling(none_stop=True, interval=2)