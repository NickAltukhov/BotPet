from keyboards.menus import back_to_menu_kb
from utils.ui import smart_update_message

def screen_contacts(bot, chat_id, message_id):
    text = """Мои контакты:
Телефон: +7-952-905-05-17
Email: perfectnc550@gmail.com
Телеграм: @nikolay_djan"""

    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=back_to_menu_kb(), message_id=message_id)