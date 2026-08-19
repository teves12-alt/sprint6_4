from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators import OrderPageLocators


class OrderPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    # ---------------------------------------------------------
    # Методы для заполнения полей формы заказа
    # ---------------------------------------------------------

    def input_first_name(self, name: str):
        """Вводит имя в поле 'Имя'."""
        field = self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.ORDER_FIRST_NAME_FIELD)
        )
        field.clear()
        field.send_keys(name)

    def input_phone(self, phone: str):
        """Вводит телефон в поле 'Телефон'."""
        field = self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.ORDER_PHONE_FIELD)
        )
        field.clear()
        field.send_keys(phone)

    def click_agree_checkbox(self):
        """Кликает чекбокс согласия (если есть)."""
        checkbox = self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.ORDER_AGREE_CHECKBOX)
        )
        if not checkbox.is_selected():
            checkbox.click()

    # ---------------------------------------------------------
    # Отправка заказа и проверка результата
    # ---------------------------------------------------------

    def submit_order(self):
        """Нажимает кнопку отправки заказа."""
        btn = self.wait.until(
            EC.element_to_be_clickable(OrderPageLocators.ORDER_SUBMIT_BTN)
        )
        btn.click()

    def get_success_text(self) -> str:
        """Получает текст из модального окна успеха."""
        modal_text_el = self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.SUCCESS_MODAL_TEXT)
        )
        return modal_text_el.text

    def verify_success_modal(self):
        """
        Ждёт появления модального окна и проверяет, что там есть текст об успехе.
        Если текста нет — тест падает с понятным сообщением (для Allure).
        """
        # 1. Ждём появления самого модального окна (контейнера)
        self.wait.until(
            EC.visibility_of_element_located(OrderPageLocators.SUCCESS_MODAL)
        )

        # 2. Получаем текст
        success_text = self.get_success_text()

        # 3. Проверяем ключевые слова
        if not ("создан" in success_text.lower() or "успешно" in success_text.lower()):
            raise AssertionError(
                f"Ожидался текст об успехе в модальном окне, но найдено: '{success_text}'"
            )

    # ---------------------------------------------------------
    # Работа с внешними ссылками (вкладки) — Дзен
    # ---------------------------------------------------------

    def switch_to_dzen_and_verify(self):
        """
        Переключается на новую вкладку и проверяет, что это Дзен.
        Предполагается, что ссылка уже была нажата ранее (в другом методе).
        Вся логика переключения и проверки — здесь, в тесте ничего лишнего.
        """
        original_handle = self.driver.current_window_handle

        # Ждём появления новой вкладки
        self.wait.until(lambda d: len(d.window_handles) > 1)

        # Ищем новую вкладку (та, которая НЕ original_handle)
        new_handle = None
        for handle in self.driver.window_handles:
            if handle != original_handle:
                new_handle = handle
                break

        if new_handle is None:
            raise AssertionError("Не удалось найти новую вкладку после клика!")

        # Переключаемся на неё
        self.driver.switch_to.window(new_handle)

        # Ждём и проверяем, что это действительно Дзен
        try:
            self.wait.until(
                lambda d: "Дзен" in d.title or "dzen.ru" in d.current_url
            )
        except Exception as e:
            current_url = self.driver.current_url
            raise AssertionError(
                f"Не удалось подтвердить переход на Дзен. "
                f"Текущий URL: {current_url}. Ошибка: {e}"
            )
