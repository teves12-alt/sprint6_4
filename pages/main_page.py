# pages/main_page.py
from selenium.webdriver.support.ui import WebDriverWait

class MainPage:
    # ... твои существующие методы (accept_cookies, click_order_button и т.д.) ...

    def assert_on_main_page(self):
        """
        Ждет, пока URL будет содержать '/constructor'.
        Если не дождался за 10 сек — тест падает с понятной ошибкой.
        Никаких возвратов True/False!
        """
        wait = WebDriverWait(self.driver, 10)
        try:
            wait.until(lambda d: "/constructor" in d.current_url)
        except Exception as e:
            # Формируем красивое сообщение об ошибке
            raise AssertionError(
                f"Не удалось подтвердить переход на главную страницу. "
                f"Текущий URL: {self.driver.current_url}. Ошибка: {e}"
            )