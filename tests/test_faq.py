import pytest
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.main_page import MainPage
from locators import MainPageLocators


class TestFAQ:
    """
    Класс для тестов раздела FAQ.
    Используется ООП-подход для группировки тестов.
    """

    def setup_method(self, driver):
        """
        Этот метод запускается ПЕРЕД каждым тестом внутри класса.
        Pytest автоматически передает сюда фикстуру driver из conftest.py.
        Здесь мы инициализируем объекты страницы и ожидания.
        """
        self.driver = driver
        self.main_page = MainPage(self.driver)
        # Создаем объект ожидания на 10 секунд для стабильности тестов
        self.wait = WebDriverWait(self.driver, 10)

    @pytest.mark.parametrize("question_index", [0, 1, 2, 3, 4], ids=lambda x: f"FAQ_Idx_{x}")
    def test_faq_dropdown(self, question_index):
        """
        Тест проверяет, что при клике на вопрос в FAQ раскрывается ответ.
        Аргумент question_index приходит из параметризации.
        """
        # 1. Подготовка: принимаем куки, чтобы они не мешали кликам
        self.main_page.accept_cookies()

        # 2. Находим ВСЕ вопросы на странице
        questions = self.driver.find_elements(*MainPageLocators.FAQ_ITEMS_LIST)

        # 3. Защита: если вопросов меньше, чем индекс, который мы хотим проверить,
        # пропускаем этот конкретный прогон параметризации (тест не падает, а помечается как Skipped)
        if question_index >= len(questions):
            pytest.skip(f"На странице только {len(questions)} вопросов. Тест для индекса {question_index} пропущен.")

        # 4. Выбираем конкретный вопрос по индексу
        target_question = questions[question_index]

        # 5. Кликаем по заголовку вопроса
        target_question.click()

        # 6. ВАЖНО: Ждем появления текста ответа ВНУТРИ этого конкретного вопроса.
        # Используем lambda-функцию, чтобы искать элемент строго внутри target_question.
        # Это защищает от ошибок, если на странице несколько одинаковых ответов.
        try:
            answer_element = self.wait.until(
                lambda d: target_question.find_element(*MainPageLocators.FAQ_ANSWER_TEXT),
                message=f"Ответ для вопроса №{question_index} не появился за 10 секунд."
            )
        except Exception as e:
            # Если ожидание истекло, явно сообщаем об ошибке
            pytest.fail(str(e))

        # 7. Проверки (Assertions)
        # Проверка 1: Текст ответа не пустой (убираем лишние пробелы через strip())
        assert answer_element.text.strip() != "", f"Ответ для вопроса №{question_index} пуст!"
        
        # Проверка 2: Элемент ответа действительно отображается на экране
        assert answer_element.is_displayed(), f"Ответ для вопроса №{question_index} не отображается!"

        # 8. Вывод в консоль для отчетов (Allure и т.д.)
        print(f"✅ Вопрос №{question_index} проверен. Длина текста: {len(answer_element.text)} символов.")
