from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from data import Data
class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)  # инициализируем BasePage

    def open(self,url):
        """"Открываем страницу по URL"""
        self.driver.get(url)

    def scroll_to_faq(self):
        """Прокрутка до конца страницы"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    
    def click_scooter_logo(self):
        """Клик по лого Самоката"""
        self.click_element(MainPageLocators.LOGO_SCOOTER)
        """Ждём загрузки страницы после клика"""
        self.wait.until(EC.url_to_be(Data.URL))

    def click_yandex_logo_and_switch_to_dzen(self):

        """Клик по лого Яндекса"""
        original_windows = len(self.driver.window_handles)
        self.click_element(MainPageLocators.LOGO_YANDEX)
        WebDriverWait(self.driver, 10).until(EC.number_of_windows_to_be(2))
        
        # Ждём открытия новой вкладки
        self.wait.until(lambda driver: len(driver.window_handles) > original_windows)

        # Переход на новую вкладку
        new_window = self.driver.window_handles[-1]
        self.driver.switch_to.window(new_window)

        # Ожидание загрузки страницы
        self.wait.until(EC.url_to_be(Data.url_dzen))


    def accept_cookies(self):
        """Принимаем куки, если всплывающее окно появилось"""
        if self.is_displayed(MainPageLocators.BUTTON_COOKIES):
            self.click_element(MainPageLocators.BUTTON_COOKIES)

    def click_top_order_button(self):
        """Клик по верхней кнопке Заказать"""
        self.accept_cookies()
        self.click_element(MainPageLocators.ORDER_TOP_BUTTON)

    def click_bottom_order_button(self):
        """Клик по нижней кнопке Заказать"""
        self.accept_cookies()
        self.click_element(MainPageLocators.ORDER_BOTTOM_BUTTON)
    
    def click_faq_question(self,index):
        """Кликаем на вопрос""" 
        self.click_element(MainPageLocators.FAQ_QUESTIONS[index])
        
    def get_faq_answer_text(self, index):
        """Получаем текст ответа"""
        return self.get_text(MainPageLocators.FAQ_ANSWER[index])