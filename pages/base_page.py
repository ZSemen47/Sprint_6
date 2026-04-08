from data import Data
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    # в этой странице описываются базовые методы, которые будет применять на ЛЮБОЙ странице, с которой будем взаимодействовать
    # без BasePage не бывает PageObject - это основа
    def __init__(self, driver):
        self.driver = driver  # это тот самый драйвер который создаем в текстуре
        self.timeout = 5  # макс время которое мы будем ждать пока не найдется какой-нибудь элемент
        self.wait = WebDriverWait(self.driver, self.timeout)  # используем wait чтобы не писать webdraiverwaut

    def go_to_url(self):
        self.driver.get(Data.main_page_url)

    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        #self.wait - это обращение к атрибуту, который задали в __init__
        return self.driver.find_element(*locator)

    def click_to_element(self, some):
        self.wait.until(expected_conditions.element_to_be_clickable(some))
        self.driver.find_element(*some).click()

    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text

    def format_locators(self, locator_1, num):
        method, locator = locator_1 #разделяем By.XPATH, '//*[@id="accordion__heading-{}"]' на две переменные
        locator = locator.format(num) #подставляем в {} num
        return method, locator

    def wait_text(self, locator, text):
        self.wait.until_not(expected_conditions.text_to_be_present_in_element(locator, text))
        self.driver.find_element(*locator).text

    def scroll_to_element(self, locator):
        element = self.find_element_with_wait(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    def add_text_to_element(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

