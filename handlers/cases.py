from keyboards.menus import cases_list_kb
from utils.ui import smart_update_message

def screen_cases(bot, chat_id, message_id):
    text = """Кейсы (от простых к более сложным):"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=cases_list_kb(), message_id=message_id)
