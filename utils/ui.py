def smart_update_message(bot, chat_id, text, reply_markup, message_id=None):
    """
    Универсальное обновление интерфейса.

    1. Пытаемся отредактировать сообщение
    2. Если не вышло — удаляем старое
    3. Отправляем новое
    """

    if message_id:
        try:
            bot.edit_message_text(
                text=text,
                chat_id=chat_id,
                message_id=message_id,
                reply_markup=reply_markup
            )
            return  # успех — выходим
        except Exception as e:
            # print(e)  # можно включить для отладки

            # Пробуем удалить старое сообщение
            try:
                bot.delete_message(chat_id, message_id)
            except:
                pass  # если не удалилось — не критично

    # Отправляем новое сообщение (если edit не сработал)
    bot.send_message(chat_id, text, reply_markup=reply_markup)