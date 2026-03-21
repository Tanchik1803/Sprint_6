from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators

class OrderPage(BasePage):

    def __init__(self, driver):
        self.driver = driver
    
    def __init__(self, driver):
        super().__init__(driver)  # инициализируем BasePage

    def fill_first_page(self, first_name, surname, address, metro_station, phone_number):
        """Заполняем первую часть формы заказа"""
        self.send_keys(OrderPageLocators.NAME_INPUT, first_name)
        self.send_keys(OrderPageLocators.SURNAME_INPUT, surname)
        self.send_keys(OrderPageLocators.ADDRESS_INPUT, address)
        self.click_element(OrderPageLocators.METRO_INPUT)
        self.click_element(OrderPageLocators.metro_station_locator(metro_station))
        self.send_keys(OrderPageLocators.PHONE_INPUT, phone_number)
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    def fill_second_page(self, delivery_date, rental_period, color, comment):
        """Заполняем вторую часть формы заказа"""
        self.send_keys(OrderPageLocators.DELIVERY_DATE, delivery_date)
        self.click_element(OrderPageLocators.RENTAL_PERIOD)
        self.click_element(OrderPageLocators.rental_period_locator(rental_period))
        self.click_element(OrderPageLocators.color_locator(color))
        self.send_keys(OrderPageLocators.COMMENT_INPUT, comment)
        self.click_element(OrderPageLocators.ORDER_BUTTON)

    def confirm_order(self):
        """Подтверждение заказа"""
        self.click_element(OrderPageLocators.CONFIRM_ORDER_BUTTON)

    def get_success_message(self):
        """Получаем сообщение о создании заказа"""
        return self.get_text(OrderPageLocators.SUCCESS_MESSAGE)

    def is_order_confirmed(self):
        """Проверяем, появилось ли сообщение об успешном создании заказа."""
        return self.is_displayed(OrderPageLocators.SUCCESS_MESSAGE)