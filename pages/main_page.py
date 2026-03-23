from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from data import Data
class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)  # инициализируем BasePage

    def click_scooter_logo(self):
        """Клик по лого Самоката"""
        self.click_element(MainPageLocators.LOGO_SCOOTER)
        """Ждём загрузки страницы после клика"""
        self.wait_for_url(Data.URL)

    def click_yandex_logo_and_switch_to_dzen(self):
        """Клик по лого Яндекса"""
        original_windows = len(self.get_window_handles())
        self.click_element(MainPageLocators.LOGO_YANDEX)
        self.wait_for_new_window(2)
        
        # Переход на новую вкладку
        new_window = self.get_window_handles()[-1]
        self.switch_to_window(new_window)
        # Ожидание загрузки страницы
        self.wait_for_url(Data.url_dzen)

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
    
    def scroll_to_faq(self):
        """Прокрутка до FAQ"""
        self.scroll_to_bottom()
    
    def click_faq_question(self,index):
        """Кликаем на вопрос""" 
        self.click_element(MainPageLocators.FAQ_QUESTIONS[index])
        
    def get_faq_answer_text(self, index):
        """Получаем текст ответа"""
        return self.get_text(MainPageLocators.FAQ_ANSWER[index])