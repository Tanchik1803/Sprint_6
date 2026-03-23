import allure
import pytest
from pages.main_page import MainPage
from data import Data

class TestMainPage:

    @allure.title('Проверка при нажатии на логотип «Самокат» переходим на домашнюю страницу сервиса')
    
    def test_click_scooter_logo(self,driver):
        #self.driver = driver
        self.main_page = MainPage(driver)
        self.main_page.open(Data.URL)
        self.main_page.click_scooter_logo()
        assert self.main_page.get_current_url() == Data.URL, "Не произошел переход на главную страницу"


    @allure.title("Проверка перехода по логотипу Яндекса на главную страницу Дзена.")
    def test_click_yandex_logo_and_switch_to_dzen(self,driver):
        #self.driver = driver
        self.main_page = MainPage(driver)
        self.main_page.open(Data.URL)
        self.main_page.click_yandex_logo_and_switch_to_dzen()
        assert Data.url_dzen == self.main_page.get_current_url(), "Не произошел переход на страницу Дзена"