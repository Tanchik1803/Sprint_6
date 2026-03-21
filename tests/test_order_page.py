import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Data

@allure.feature("Order Flow")
class TestOrderPage:
    
    @allure.title("Позитивный сценарий заказа самоката через верхнюю кнопку «Заказать»")
    def test_order_top_scooter(self, driver):
        """Проверяет успешное создание заказа."""
        self.main_page = MainPage(driver)
        self.main_page.open(Data.URL)
        self.main_page.accept_cookies()
        self.order_page = OrderPage(driver)
        #Нажимаем на кнопку "Заказать"
        self.main_page.click_top_order_button()
        # Заполнение первой страницы
        self.order_page.fill_first_page(
            first_name="Анна",
            surname="Петрова",
            address="Москва, ул. Ленина, 10",
            metro_station="Сокольники",
            phone_number="+79123456789"
        )

        # Заполнение второй страницы
        self.order_page.fill_second_page(
            delivery_date="11.03.2026",
            rental_period="сутки",
            color="чёрный жемчуг",
            comment="Оставьте у двери"
        )

        # Подтверждение заказа
        self.order_page.confirm_order()

        # Проверка сообщения об успехе
        assert self.order_page.is_order_confirmed(), "Сообщение об успешном завершении заказа не сформировалось"

    @allure.title("Позитивный сценарий заказа самоката через нижнюю кнопку «Заказать»")
    def test_order_bottom_scooter(self, driver):
        """Проверяет успешное создание заказа."""
        self.main_page = MainPage(driver)
        self.main_page.open(Data.URL)
        self.main_page.accept_cookies()
        self.order_page = OrderPage(driver)
        #Нажимаем на кнопку "Заказать"
        self.main_page.click_bottom_order_button()
        # Заполнение первой страницы
        self.order_page.fill_first_page(
            first_name="Иван",
            surname="Иванов",
            address="Москва, ул. Пушкина, 5",
            metro_station="Красносельская",
            phone_number="+79991234567"
        )

        # Заполнение второй страницы
        self.order_page.fill_second_page(
            delivery_date="15.03.2026",
            rental_period="четверо суток",
            color="серая безысходность",
            comment="Не звонить"
        )

        # Подтверждение заказа
        self.order_page.confirm_order()

        # Проверка сообщения об успехе
        assert self.order_page.is_order_confirmed(), "Сообщение об успешном завершении заказа не сформировалось"