import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage

@pytest.mark.parametrize(
    "name, phone",
    [
        ("Иван Иванов", "+79990000001"),
        ("Пётр Петров", "+79990000002"),
    ],
    ids=["order_ivan", "order_petr"],
)
@allure.feature("Заказ самоката")
@allure.story("Позитивный сценарий заказа")
def test_order_positive_flow(driver, name, phone):
    """
    Позитивный сценарий заказа.
    Принцип POM: тест знает ЧТО проверить, но не знает КАК это делается технически.
    """
    # 1. Инициализация Page Objects
    main_page = MainPage(driver)
    order_page = OrderPage(driver)

    with allure.step("Шаг 1: Принятие куки и переход к форме заказа"):
        main_page.accept_cookies()
        # Клик по кнопке тоже внутри страницы (или отдельный метод, если логика сложная)
        main_page.click_order_button()

    with allure.step("Шаг 2: Заполнение формы заказа"):
        order_page.input_first_name(name)
        order_page.input_phone(phone)
        # Если нужны другие поля — раскомментируй:
        # order_page.input_metro("Войковская")

    with allure.step("Шаг 3: Отправка заказа и проверка успеха"):
        order_page.submit_order()
        # Метод внутри OrderPage сам ждет появления модального окна и проверяет текст
        order_page.verify_success_modal()

    with allure.step("Шаг 4: Возврат на главную через логотип"):
        order_page.click_logo_scooter()
        # Метод внутри MainPage сам ждет нужного URL и делает assert
        main_page.assert_on_main_page()

    with allure.step("Шаг 5: Переход в Дзен через логотип Яндекса"):
        order_page.click_logo_yandex()
        # Метод внутри OrderPage сам ждет новую вкладку, переключается и проверяет, что это Дзен
        order_page.switch_to_dzen_and_verify()