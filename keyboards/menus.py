from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton


# Главное меню
def main_menu_kb():
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton(
            text='HeadHunter резюме',
            url='https://novosibirsk.hh.ru/resume/6aff6598ff0f3bc1110039ed1f4a6f51624668'
        ),
        InlineKeyboardButton(text='🤖 Мои кейсы', callback_data='cases'),
        InlineKeyboardButton(text='✉ Контакты', callback_data='contacts')
    )
    return kb

# Клавиатура "назад в меню"
def back_to_menu_kb():
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(InlineKeyboardButton(text='🏠 Главное меню', callback_data='main_menu'))
    return kb



# 👇 Клавиатура списка кейсов
def cases_list_kb():
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton(text='🏠 Главное меню', callback_data='main_menu'),
        InlineKeyboardButton(text='Нахождение наиболее близкой даты', callback_data='case_blizh_date'),
        InlineKeyboardButton(text='Преобразование неструктурированной инф.', callback_data='case_nestr_inf'),
        InlineKeyboardButton(text='Парсинг сайтов', callback_data='case_parsing'),
        InlineKeyboardButton(text='EDA анализ', callback_data='case_eda'),
        InlineKeyboardButton(text='A/B тестирование', callback_data='case_ab'),
        InlineKeyboardButton(text='Нечеткое сравнение наименований', callback_data='case_nech_srav'),
        InlineKeyboardButton(text='Кластеризация и множественное предсказание', callback_data='case_klaster_pred'),
        InlineKeyboardButton(text='Предсказание цен на недвижимость', callback_data='case_pred_price'),
        InlineKeyboardButton(text='Другое', callback_data='case_other')
    )
    return kb


# 👇 Клавиатура конкретного кейса
def case_detail_kb(github_url):
    kb = InlineKeyboardMarkup(row_width=1)
    kb.add(
        InlineKeyboardButton(text='🔗 Ссылка на проект', url=github_url),
        InlineKeyboardButton(text='⬅️ Назад к кейсам', callback_data='cases'),
        InlineKeyboardButton(text='🏠 Главное меню', callback_data='main_menu')
    )
    return kb