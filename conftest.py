import pytest
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

@pytest.fixture(scope="function")
def driver():
    options = Options()
    try:
        driver = webdriver.Firefox(options=options)
        driver.maximize_window()
        driver.implicitly_wait(10)
        driver.set_page_load_timeout(30)
        yield driver
    except Exception as e:
        pytest.fail(f"Ошибка инициализации Firefox: {e}")
    finally:
        if 'driver' in locals():
            driver.quit()
