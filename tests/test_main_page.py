import allure
import pytest
from selenium.webdriver.support.ui import WebDriverWait
from pages.main_page import MainPage
from selenium.webdriver.support import expected_conditions as EC
from data import Data

class TestMainPage:
    def setup_method(self):
        pass

    @allure.title('Проверка при нажатии на логотип «Самокат» переходим на домашнюю страницу сервиса')
    
    def test_click_scooter_logo(self,driver):
        self.driver = driver
        self.driver.get(Data.URL)
        self.main_page = MainPage(driver)
        self.main_page.click_scooter_logo()
        assert self.driver.current_url == Data.URL, "Не произошел переход на главную страницу"


    @allure.title("Проверка перехода по логотипу Яндекса на главную страницу Дзена.")
    def test_click_yandex_logo(self,driver):
        self.driver = driver
        self.driver.get(Data.URL)
        self.main_page = MainPage(driver)
        self.main_page.click_yandex_logo()
        WebDriverWait(self.driver, 10).until(EC.number_of_windows_to_be(2))

        # Переход на новую вкладку
        self.driver.switch_to.window(self.driver.window_handles[1])

        # Ожидание загрузки страницы
        WebDriverWait(self.driver, 10).until(EC.url_to_be(Data.url_dzen))
        assert Data.url_dzen == self.driver.current_url, "Не произошел переход на страницу Дзена"