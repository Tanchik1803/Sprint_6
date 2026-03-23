from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait

class OrderPageLocators:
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

    @staticmethod
    def metro_station_locator(metro_station):
        return (By.XPATH, f".//div[@class='select-search__select']//button[contains(., '{metro_station}')]")

    @staticmethod
    def rental_period_locator(rental_period):
        return (By.XPATH, f"//div[text()='{rental_period}']")

    @staticmethod
    def color_locator(color):
        return (By.XPATH, f".//label[text()='{color}']")