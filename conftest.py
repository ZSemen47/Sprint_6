from selenium import webdriver
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage


@pytest.fixture
def driver():
    driver = webdriver.Firefox() #driver по сути является экземпляром нашего браузера
    yield driver
    driver.quit()

@pytest.fixture
def main_page(driver): #в эту фикстуру передаем дравйвер
    page = MainPage(driver) #создаем объект класса
    return page

@pytest.fixture
def order_page(driver):
    page = OrderPage(driver)
    return page