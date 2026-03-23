class Data:
    URL = "https://qa-scooter.praktikum-services.ru/"
    url_dzen = "https://dzen.ru/?yredirect=true"

    #Данные для теста верхней кнопки заказа
    TOP_ORDER_DATA = {
        "first_name": "Анна",
        "surname": "Петрова",
        "address": "Москва, ул. Ленина, 10",
        "metro_station": "Сокольники",
        "phone_number": "+79123456789",
        "delivery_date": "11.03.2026",
        "rental_period": "сутки",
        "color": "чёрный жемчуг",
        "comment": "Оставьте у двери"
    }

    #Данные для теста нижней кнопки заказа
    BOTTOM_ORDER_DATA = {
        "first_name": "Иван",
        "surname": "Иванов",
        "address": "Москва, ул. Пушкина, 5",
        "metro_station": "Красносельская",
        "phone_number": "+79991234567",
        "delivery_date": "15.03.2026",
        "rental_period": "четверо суток",
        "color": "серая безысходность",
        "comment": "Не звонить"
    }