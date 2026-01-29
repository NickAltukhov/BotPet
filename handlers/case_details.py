from keyboards.menus import case_detail_kb
from utils.ui import smart_update_message

def screen_case_blizh_date(bot, chat_id, message_id):
    text = """Кейс по нахождению наиболее близкой даты звонка при сопоставлении двух выгрузок из разных программ, а также по выявлению звонков нарушающих ФЗ-230 (телефонные звонки могут осуществляться не более одного раза в день, двух раз в неделю и восьми раз в месяц).
"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=case_detail_kb("https://github.com/NickAltukhov/Portfolio2026/tree/main/1%20%D0%B1%D0%BB%D0%B8%D0%B6%D0%B0%D0%B9%D1%88%D0%B8%D0%B5%20%D0%B4%D0%B0%D1%82%D1%8B"), message_id=message_id)


def screen_case_nestr_inf(bot, chat_id, message_id):
    text = """Преобразование неструктурированной информации со всех листов из всех файлов, находящихся в папке, в табличный формат для дальнейшего анализа.
"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=case_detail_kb("https://github.com/NickAltukhov/Portfolio2026/tree/main/2%20%D0%BD%D0%B5%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%82%D1%83%D1%80%D0%B8%D1%80%D0%BE%D0%B2%D0%B0%D0%BD%D0%BD%D0%B0%D1%8F%20%D0%B8%D0%BD%D1%84"), message_id=message_id)

def screen_case_parsing(bot, chat_id, message_id):
    text = """Парсинг сайтов kinogo, kns и regard с помощью библиотеки selenium.
"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=case_detail_kb("https://github.com/NickAltukhov/Portfolio2026/tree/main/3%20%D0%BF%D0%B0%D1%80%D1%81%D0%B8%D0%BD%D0%B3"), message_id=message_id)

def screen_case_eda(bot, chat_id, message_id):
    text = """Разведочный анализ данных на примере кинофильмов и сериалов.
"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=case_detail_kb("https://github.com/NickAltukhov/Portfolio2026/tree/main/4%20netflix_eda"), message_id=message_id)

def screen_case_ab(bot, chat_id, message_id):
    text = """A/B тестирование на примере датасета по продажам в супермаркете.
"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=case_detail_kb("https://github.com/NickAltukhov/Portfolio2026/tree/main/5%20supermarket_sales_ab"), message_id=message_id)

def screen_case_nech_srav(bot, chat_id, message_id):
    text = """Примеры реализаций нечеткого сравнения. Включает в себя:
- Кейс по нечеткому сравнению наименований шин между выгрузками из разных программ с целью подтягивания кодов из 1C
- Кейс по нечеткому сравнению текстовых значений и анализу стоимости телефонов из двух разных интернет-магазинов
- Тестирование реализованного мною класса WeighedFuzzyTextProcessor, который включает в себя взвешенное решение двух алгоритмов:
Общеизвестный алгоритм token_set_ratio и мой личный алгоритм для нечеткого сравнения строк:
1) Удаляем из текста все, кроме букв и цифр (даже пробелы удаляются).
2) Создаем n-граммы (последовательности из n символов).
3) Одна функция будет создавать последовательности из 1, 2, 3 символов. Вторая - из 1, 2, 3, 4 символов.
4) Затем подсчитываем количество вхождений каждой n-граммы для каждой строки.
5) Применяем косинусное сходство.
6) Выделяем по 2 наилучших сходства.
После чего создаем взвешенное сходство, использующее плюсы всех методов и выбирает наилучший метод для конкретного случая.
"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=case_detail_kb("https://github.com/NickAltukhov/Portfolio2026/tree/main/6%20%D0%BD%D0%B5%D1%87%D0%B5%D1%82%D0%BA%D0%BE%D0%B5%20%D1%81%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5"), message_id=message_id)

def screen_case_klaster_pred(bot, chat_id, message_id):
    text = """Предсказание [нескольких] жанров фильма с помощью моделей машинного обучения и кластеризация фильмов по их описаниям.
"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=case_detail_kb("https://github.com/NickAltukhov/Portfolio2026/tree/main/7%20%D0%BF%D1%80%D0%B5%D0%B4%D1%81%D0%BA%D0%B0%D0%B7%D0%B0%D0%BD%D0%B8%D0%B5%20%D0%B8%20%D0%BA%D0%BB%D0%B0%D1%81%D1%82%D0%B5%D1%80%D0%B8%D0%B7%D0%B0%D1%86%D0%B8%D1%8F"), message_id=message_id)

def screen_case_pred_price(bot, chat_id, message_id):
    text = """Предсказание цен на недвижимость с помощью моделей машинного обучения. Был использован датасет с сайта Kaggle, содержащий информацию о различных характеристиках недвижимости и их ценах.
Лучший полученный результат - 0.12196 RMSE (проверялось настоящей выборкой на сайте Kaggle), что является лучшим результатом в сравнении с результатами, полученными во время прохождения соревнования в 2016 году.
P.S. так как был проделан огромный объем работы, ноутбук является скорее черновым вариантом и содержит не так много комментариев.
"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=case_detail_kb("https://github.com/NickAltukhov/Portfolio2026/tree/main/8%20House%20prices"), message_id=message_id)

def screen_case_other(bot, chat_id, message_id):
    text = """Другое.
"""
    smart_update_message(bot=bot, chat_id=chat_id, text=text, reply_markup=case_detail_kb("https://github.com/NickAltukhov/Portfolio2026/tree/main/9%20draft"), message_id=message_id)