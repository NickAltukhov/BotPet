from keyboards.menus import main_menu_kb
from utils.ui import smart_update_message

def screen_main_menu(bot, chat_id, first_name, message_id=None):
    """
    Экран главного меню.
    Если message_id передан → редактируем сообщение.
    Иначе отправляем новое.
    """

    text = f"""Привет, {first_name}.
Меня зовут Николай Алтухов и это мой телеграм бот, в котором я собрал некоторые свои пет-проекты по анализу данных. Бот написан на python с помощью библиотеки Telebot.
"""

    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=main_menu_kb(), message_id=message_id)