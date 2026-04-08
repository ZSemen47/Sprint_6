import allure

from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class MainPage(BasePage):
    #нужно добавить действия с элементами как метод
    question_button = By.XPATH, '//*[@id="accordion__heading-{}"]'
    answer_button = By.XPATH, '//*[@id="accordion__panel-{}"]'
    question_to_scroll = By.XPATH, '//*[@id="accordion__heading-7"]'

    @allure.step('Кликнуть на вопрос {num}')
    def click_at_the_question(self, num):
        locator_q_formatted = self.format_locators(self.question_button, num)
        self.scroll_to_element(self.question_to_scroll)
        self.click_to_element(locator_q_formatted)

    @allure.step('Получить текст вопроса {num}')
    def get_text_from_question(self, num):
        locator_q_formatted = self.format_locators(self.answer_button, num)
        return self.get_text_from_element(locator_q_formatted)

    @allure.step('Промотать страницу до вопросов')
    def scroll_to_question(self):
        element = self.find_element_with_wait(self.question_to_scroll)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)