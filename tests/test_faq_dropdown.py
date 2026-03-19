from pages.main_page import MainPage
import allure
import pytest
from pages.main_page import MainPage
from data import Data

@allure.feature("FAQ")
class TestFAQDropdown:
    
    def setup_method(self):
        """Инициализация страницы перед новым тестом"""
        pass
    

    @allure.title("Проверка открытия текста в FAQ")
    @pytest.mark.parametrize("question_index, expected_text", [
        (0, "Сутки — 400 рублей. Оплата курьеру — наличными или картой."),
        (1, "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."),
        (2, "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."),
        (3, "Только начиная с завтрашнего дня. Но скоро станем расторопнее."),
        (4, "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."),
        (5, "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."),
        (6, "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."),
        (7, "Да, обязательно. Всем самокатов! И Москве, и Московской области.")
    ])
    def test_faq_dropdown_text(self, driver, question_index, expected_text):
        self.driver = driver 
        self.driver.get(Data.URL)
        self.main_page = MainPage(driver)
        """Прокрутка до конца страницы"""
        self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")

        """Проверка текста ответа в FAQ при клике на вопрос"""
        self.main_page.click_faq_question(question_index)
        actual_text = self.main_page.get_faq_answer_text(question_index)
        assert actual_text == expected_text, (
            f"Текст ответа на вопрос {question_index} не совпадает с ожидаемым.\n"
            f"Ожидаемо: {expected_text}\n"
            f"Фактически: {actual_text}"
        )
        