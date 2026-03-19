from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class MainPage(BasePage):

    #Кнопки "Заказать"
    ORDER_TOP_BUTTON = (By.XPATH, "//div[contains(@class, 'Header_Nav')]//button[text()='Заказать']")
    ORDER_BOTTOM_BUTTON = (By.XPATH, "//div[contains(@class, 'Home_FinishButton')]//button[text()='Заказать']")

    #Логотипы
    LOGO_SCOOTER =  (By.XPATH, "//a[contains(@class, 'Header_LogoScooter')]")
    LOGO_YANDEX = (By.XPATH, "//a[contains(@class, 'Header_LogoYandex')]")

    #Закрытие всплывашки(Куки)
    BUTTON_COOKIES = (By.ID, "rcc-confirm-button")

    #FAQ (вопросы и ответы)
    FAQ_QUESTIONS = [
        (By.ID, "accordion__heading-0"),
        (By.ID, "accordion__heading-1"),
        (By.ID, "accordion__heading-2"),
        (By.ID, "accordion__heading-3"),
        (By.ID, "accordion__heading-4"),
        (By.ID, "accordion__heading-5"),
        (By.ID, "accordion__heading-6"),
        (By.ID, "accordion__heading-7")

    ]

    FAQ_ANSWER = [
        (By.ID, "accordion__panel-0"),
        (By.ID, "accordion__panel-1"),
        (By.ID, "accordion__panel-2"),
        (By.ID, "accordion__panel-3"),
        (By.ID, "accordion__panel-4"),
        (By.ID, "accordion__panel-5"),
        (By.ID, "accordion__panel-6"),
        (By.ID, "accordion__panel-7")

    ]

    def __init__(self, driver):
        super().__init__(driver)  # инициализируем BasePage

    def click_scooter_logo(self):
        """Клик по лого Самоката"""
        self.click_element(self.LOGO_SCOOTER)

    def click_yandex_logo(self):
        """Клик по лого Яндекса"""
        self.click_element(self.LOGO_YANDEX)

    def accept_cookies(self):
        """Принимаем куки, если всплывающее окно появилось"""
        if self.is_displayed(self.BUTTON_COOKIES):
            self.click_element(self.BUTTON_COOKIES)

    def click_order_button(self, button_type="top"):
        """Клик по кнопке Заказать"""
        self.accept_cookies()  # сначала принимаем куки, если нужно
        if button_type == "top":
            self.click_element(self.ORDER_TOP_BUTTON)
        else:
            self.click_element(self.ORDER_BOTTOM_BUTTON)

    def click_faq_question(self,index):
        """Кликаем на вопрос""" 
        self.click_element(self.FAQ_QUESTIONS[index])
        
    def get_faq_answer_text(self, index):
        """Получаем текст ответа"""
        return self.get_text(self.FAQ_ANSWER[index])