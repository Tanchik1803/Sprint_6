from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException 


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # время ожидания — 10 секунд

    def click_element(self, locator):
        #Клик на элемент
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def find_element(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))
    
    def send_keys(self, locator, text):
        #Вводит текст в поле
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def get_text(self, locator):
        #Получаем текст элемента
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def is_displayed(self, locator):
        #Проверяем, отображается ли элемент
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False