from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException 


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)  # время ожидания — 10 секунд

    def open(self,url):
        """"Открываем страницу по URL"""
        self.driver.get(url)
    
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
        
    def scroll_to_bottom(self):
        """Прокрутка до конца страницы"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

    def get_current_url(self):
        """Получает текущий URL"""
        return self.driver.current_url
    
    def wait_for_url(self, expected_url):
        """Ждём загрузки страницы после клика"""
        self.wait.until(EC.url_to_be(expected_url))

    def get_window_handles(self):
        return self.driver.window_handles
    
    def switch_to_window(self,window_handle):
        """Переключается на окно"""
        self.driver.switch_to.window(window_handle)

    def wait_for_new_window(self, expected_count):
        """Ждет открытия нового окна"""
        self.wait.until(EC.number_of_windows_to_be(expected_count))