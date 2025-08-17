import allure
from UI_test.pages.market_page import MarketDeliveryPage


@allure.feature("Поиск товаров")
@allure.title("Проверка категории Бургеры")
@allure.tag("web", "search")
def test_burgers_category():
    """Тест проверяет переход в категорию 'Бургеры'"""

    with allure.step("Инициализация страницы Яндекс.Маркет Доставки"):
        page = MarketDeliveryPage()

    try:
        with allure.step("Открытие главной страницы"):
            page.open()

        with allure.step("Клик по категории 'Бургеры'"):
            page.click_burgers_category()

        with allure.step("Проверка что открылась правильная категория"):
            # Проверка URL содержит категорию бургеров
            assert "burgers" in page.driver.current_url.lower(), \
                "URL не содержит идентификатор категории бургеров"

    finally:
        with allure.step("Закрытие браузера"):
            page.close()
