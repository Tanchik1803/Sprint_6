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
        info = Data.TOP_ORDER_DATA
        
        self.main_page = MainPage(driver)
        self.main_page.open(Data.URL)
        self.main_page.accept_cookies()
        self.order_page = OrderPage(driver)
        #Нажимаем на кнопку "Заказать"
        self.main_page.click_top_order_button()
        # Заполнение первой страницы
        self.order_page.fill_first_page(
            first_name=info["first_name"],
            surname=info["surname"],
            address=info["address"],
            metro_station=info["metro_station"],
            phone_number=info["phone_number"]
        )

        # Заполнение второй страницы
        self.order_page.fill_second_page(
            delivery_date=info["delivery_date"],
            rental_period=info["rental_period"],
            color=info["color"],
            comment=info["comment"]
        )

        # Подтверждение заказа
        self.order_page.confirm_order()
        # Проверка сообщения об успехе
        assert self.order_page.is_order_confirmed(), "Сообщение об успешном завершении заказа не сформировалось"

    @allure.title("Позитивный сценарий заказа самоката через нижнюю кнопку «Заказать»")
    def test_order_bottom_scooter(self, driver):
        """Проверяет успешное создание заказа."""
        info = Data.BOTTOM_ORDER_DATA
        self.main_page = MainPage(driver)
        self.main_page.open(Data.URL)
        self.main_page.accept_cookies()
        self.order_page = OrderPage(driver)
        #Нажимаем на кнопку "Заказать"
        self.main_page.click_bottom_order_button()
        # Заполнение первой страницы
        self.order_page.fill_first_page(
            first_name=info["first_name"],
            surname=info["surname"],
            address=info["address"],
            metro_station=info["metro_station"],
            phone_number=info["phone_number"]
        )

        # Заполнение второй страницы
        self.order_page.fill_second_page(
            delivery_date=info["delivery_date"],
            rental_period=info["rental_period"],
            color=info["color"],
            comment=info["comment"]
        )

        # Подтверждение заказа
        self.order_page.confirm_order()

        # Проверка сообщения об успехе
        assert self.order_page.is_order_confirmed(), "Сообщение об успешном завершении заказа не сформировалось"