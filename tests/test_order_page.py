import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Data

@allure.feature("Order Flow")
class TestOrderPage:
    
    def setup_method(self):
        """Инициализация страниц перед новым тестом"""
        pass

    @allure.title("Позитивный сценарий заказа самоката")
    @pytest.mark.parametrize("button_type", ["top", "bottom"])
    @pytest.mark.parametrize("first_name, surname, address, metro_station, phone_number, delivery_date, rental_period, color, comment", [
        ("Анна", "Петрова", "Москва, ул. Ленина, 10", "Сокольники", "+79123456789", "11.03.2026", "сутки", "чёрный жемчуг", "Оставьте у двери"),
        ("Иван", "Иванов", "Москва, ул. Пушкина, 5", "Красносельская", "+79991234567", "15.03.2026", "четверо суток", "серая безысходность", "Не звонить")
    ])

    def test_order_scooter(self, driver, button_type, first_name, surname, address, metro_station, phone_number, delivery_date, rental_period, color, comment):
        """Проверяет успешное создание заказа."""
        self.driver = driver
        self.driver.get(Data.URL)
        self.main_page = MainPage(driver)
        self.order_page = OrderPage(driver)
        #Нажимаем на кнопку "Заказать"
        self.main_page.click_order_button(button_type)
        # Заполнение первой страницы
        self.order_page.fill_first_page(first_name, surname, address, metro_station, phone_number)
        # Заполнение второй страницы
        self.order_page.fill_second_page(delivery_date, rental_period, color, comment)
        # Подтверждение заказа
        self.order_page.confirm_order()
        # Проверка сообщения об успехе
        assert self.order_page.is_order_confirmed(), "Сообщение об успешном завершении заказа не сформировалось"
