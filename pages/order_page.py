from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage

class OrderPage(BasePage):

    def __init__(self, driver):
        self.driver = driver
        
    # Форма заказа
    NAME_INPUT = (By.XPATH, "//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, "//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, "//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, "//input[@placeholder='* Станция метро']")
    PHONE_INPUT = (By.XPATH, "//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")

    #Вторая часть формы
    DELIVERY_DATE = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")
    RENTAL_PERIOD = (By.CLASS_NAME, "Dropdown-arrow")
    COLOR_CHECKBOX = (By.XPATH, "//input[@type='checkbox']")
    COMMENT_INPUT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")
    ORDER_BUTTON = (By.XPATH, "//div[contains(@class,'Order_Buttons')]/button[contains(text(), 'Заказать')]")
    CONFIRM_ORDER_BUTTON = (By.XPATH, "//button[text()='Да']")

    #Сообщение об успешном заказе
    SUCCESS_MESSAGE = (By.XPATH, "//div[contains(@class,'Order_ModalHeader')]")


    def __init__(self, driver):
        super().__init__(driver)  # инициализируем BasePage

    def fill_first_page(self, first_name, surname, address, metro_station, phone_number):
        """Заполняем первую часть формы заказа"""
        self.send_keys(self.NAME_INPUT, first_name)
        self.send_keys(self.SURNAME_INPUT, surname)
        self.send_keys(self.ADDRESS_INPUT, address)
        self.click_element(self.METRO_INPUT)
        metro_station_locator = (By.XPATH, f".//div[@class='select-search__select']//button[contains(., '{metro_station}')]")
        self.click_element(metro_station_locator)
        self.send_keys(self.PHONE_INPUT, phone_number)
        self.click_element(self.NEXT_BUTTON)

    def fill_second_page(self, delivery_date, rental_period, color, comment):
        """Заполняем вторую часть формы заказа"""
        self.send_keys(self.DELIVERY_DATE, delivery_date)
        self.click_element(self.RENTAL_PERIOD)
        rental_period_locator = (By.XPATH, f"//div[text()='{rental_period}']")
        self.click_element(rental_period_locator)
        color_locator = (By.XPATH, f".//label[text()='{color}']")
        self.click_element(color_locator)
        self.send_keys(self.COMMENT_INPUT, comment)
        self.click_element(self.ORDER_BUTTON)

    def confirm_order(self):
        """Подтверждение заказа"""
        self.click_element(self.CONFIRM_ORDER_BUTTON)

    def get_success_message(self):
        """Получаем сообщение о создании заказа"""
        return self.get_text(self.SUCCESS_MESSAGE)

    def is_order_confirmed(self):
        """Проверяем, появилось ли сообщение об успешном создании заказа."""
        return self.is_displayed(self.SUCCESS_MESSAGE)