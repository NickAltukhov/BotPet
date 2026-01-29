from handlers.main_menu import screen_main_menu
from handlers.cases import screen_cases
from handlers.contacts import screen_contacts
from handlers.case_details import screen_case_blizh_date, screen_case_nestr_inf, screen_case_parsing, screen_case_eda, screen_case_ab, screen_case_nech_srav, screen_case_other, screen_case_klaster_pred, screen_case_pred_price


def register_handlers(bot):

    # /start
    @bot.message_handler(commands=['start'])
    def start_handler(message):
        screen_main_menu(bot, message.chat.id, message.from_user.first_name)

    # Таблица экранов
    ROUTES = {
        "main_menu": lambda call: screen_main_menu(
            bot,
            call.message.chat.id,
            call.from_user.first_name,
            call.message.message_id
        ),
        "cases": lambda call: screen_cases(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "contacts": lambda call: screen_contacts(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "case_blizh_date": lambda call: screen_case_blizh_date(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "case_nestr_inf": lambda call: screen_case_nestr_inf(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "case_parsing": lambda call: screen_case_parsing(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "case_eda": lambda call: screen_case_eda(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "case_ab": lambda call: screen_case_ab(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "case_nech_srav": lambda call: screen_case_nech_srav(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "case_klaster_pred": lambda call: screen_case_klaster_pred(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "case_pred_price": lambda call: screen_case_pred_price(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
        "case_other": lambda call: screen_case_other(
            bot,
            call.message.chat.id,
            call.message.message_id
        ),
    }

    # ОБРАБОТЧИК КНОПОК
    @bot.callback_query_handler(func=lambda call: True)
    def callback_router(call):

        # Убираем "часики" СРАЗУ
        try:
            bot.answer_callback_query(call.id)
        except:
            pass

        # Вызываем нужный экран
        route = ROUTES.get(call.data)
        if route:
            route(call)