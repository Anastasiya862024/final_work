import allure
from API_test.pages.api_client import YandexMarketDeliveryAPI


@allure.epic("Yandex Market Delivery API")
@allure.feature("Поиск магазинов")
@allure.story("Поиск магазина 'Пятерочка'")
@allure.title("Поиск магазина Пятерочка и проверка товаров")
def test_search_pyaterochka():
    api = YandexMarketDeliveryAPI()

    # Тестовые данные
    test_location = {
        "longitude": 30.33136653698719,
        "latitude": 60.05417412219289
    }

    with allure.step("Выполнить поиск магазина 'Пятерочка'"):
        response = api.search_food_items(
            search_text="пятерочка",
            location=test_location
        )
        allure.attach(str(response), name="Полный ответ API", attachment_type=allure.attachment_type.JSON)

    with allure.step("Проверить структуру ответа"):
        assert isinstance(response, dict), "Ответ должен быть словарем"
        assert "header" in response, "Должен быть заголовок с результатами"
        assert "blocks" in response, "Должны быть блоки с результатами"

    with allure.step("Проверить заголовок с количеством результатов"):
        header_text = response["header"]["text"]
        assert "результат" in header_text, "В заголовке должно быть указано количество результатов"
        allure.attach(header_text, name="Текст заголовка", attachment_type=allure.attachment_type.TEXT)

    with allure.step("Найти блоки с магазинами"):
        blocks = response["blocks"]
        assert len(blocks) > 0, "Должен быть хотя бы один блок"

        found_places = []
        for block in blocks:
            if block.get("type") == "places" and "payload" in block:
                found_places.extend(block["payload"])

        allure.attach(str(len(found_places)), name="Количество найденных магазинов",
                      attachment_type=allure.attachment_type.TEXT)

    with allure.step("Проверить наличие магазина Пятерочка"):
        assert len(found_places) > 0, "Должен быть найден хотя бы один магазин"
        first_place = found_places[0]
        allure.attach(first_place["title"], name="Название найденного магазина",
                      attachment_type=allure.attachment_type.TEXT)

    with allure.step("Проверить товары в магазине"):
        assert "items" in first_place, "У места должны быть товары"
        assert len(first_place["items"]) >= 2, "Должно быть несколько товаров"

        products = first_place["items"]
        allure.attach(str(len(products)), name="Количество найденных товаров",
                      attachment_type=allure.attachment_type.TEXT)

    with allure.step("Проверить наличие конкретных товаров"):
        product_names = [p["title"].lower() for p in products]
        allure.attach("\n".join(product_names[:5]), name="Первые 5 товаров", attachment_type=allure.attachment_type.TEXT)

        has_food_items = len(products) > 0
        assert has_food_items, "Должны быть товары в магазине"
        
        products_with_price = [p for p in products if "price" in p and p["price"]]
        assert len(products_with_price) > 0, "Должен быть хотя бы один товар с ценой"

    with allure.step("Вывести информацию о товарах"):
        products_info = [f"Найдено товаров в магазине: {len(products)}"]
        products_info.extend([f"- {product['title']} ({product['price']})" for product in products[:3]])

        allure.attach("\n".join(products_info), name="Информация о товарах",
                      attachment_type=allure.attachment_type.TEXT)
