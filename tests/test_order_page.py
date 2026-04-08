import allure
import pytest

from conftest import order_page
from data import Data
from pages.order_page import OrderPage


class TestOrderPage:

    @allure.title('Успешно оформить заказ')
    @allure.description('Появилось всплывающее окно с сообщением об успешном создании заказа')
    def test_order_has_been_successfully_created(self, order_page):
        order_page.go_to_url()
        order_page.click_to_the_top_order_button()
        order_page.set_who_is_the_scooter_for()
        order_page.set_about_rent()
        order_page.confirm_order()
        actual_result = order_page.get_text_from_final_window()
        expected_result = ('Заказ оформлен\n'
                           'Номер заказа: .  Запишите его:\n'
                           'пригодится, чтобы отслеживать статус')
        assert expected_result == actual_result

    @allure.title('Перейти на главную страницу «Самоката»')
    @allure.description('Если нажать на логотип «Самоката» произойдет переход на главную страницу «Самоката»')
    def test_when_click_on_the_samokat_logo_main_page_open(self, order_page):
        order_page.go_to_url()
        order_page.click_to_the_top_order_button()
        order_page.click_on_samokat_logo()
        actual_result = order_page.get_text_from_home_header()
        expected_result = ('Самокат\n'
                           'на пару дней\n'
                           'Привезём его прямо к вашей двери,\n'
                           'а когда накатаетесь — заберём')
        assert expected_result == actual_result

    @allure.title('Открыть главную страницу «Дзена»')
    @allure.description('Если нажать на логотип Яндекса в новом окне через редирект откроется главная страница «Дзена»')
    def test_when_click_on_yandex_logo_zen_open(self, order_page):
        order_page.go_to_url()
        order_page.click_to_the_top_order_button()
        order_page.click_on_yandex_logo()
        order_page.switch_to_another_window()
        actual_result = order_page.get_current_url()
        expected_result = 'https://dzen.ru/?yredirect=true'
        assert expected_result == actual_result
