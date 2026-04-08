from selenium.webdriver.common.keys import Keys
import allure
from data import Data
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OrderPage(BasePage):
    order_button_up = By.XPATH, "//button[@class='Button_Button__ra12g' and text()='Заказать']"
    order_button_down = By.XPATH, "//div[@class='Home_FinishButton__1_cWm']/button[text()='Заказать']"
    name_field = By.XPATH, '//input[@placeholder="* Имя"]'
    last_name_field = By.XPATH, '//input[@placeholder="* Фамилия"]'
    address_field = By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]'
    metro_field = By.XPATH, '//input[@placeholder="* Станция метро"]'
    dostoevskaya_button = By.XPATH, "//input[@class='select-search__input' and @value='Достоевская']"
    phone_field = By.XPATH, '//input[@placeholder="* Телефон: на него позвонит курьер"]'
    next_button = By.XPATH, "//button[text()='Далее']"
    cookies_button = By.XPATH, "//button[contains(@class, 'App_CookieButton') and text()='да все привыкли']"
    when_to_bring = By.XPATH, "//input[@type='text' and @placeholder='* Когда привезти самокат']"
    rental_period = By.XPATH, "//div[@class='Dropdown-placeholder' and text()='* Срок аренды']"
    one_day = By.XPATH, "//div[@class='Dropdown-option' and text()='сутки']"
    checkbox_black = By.ID, "black"
    comment_for_courier = By.XPATH, "//input[@placeholder='Комментарий для курьера']"
    order_button_in_about_rent = By.XPATH, "//button[contains(@class, 'Button_Middle__1CSJM') and text()='Заказать']"
    modal_window = By.CLASS_NAME, "Order_ModalHeader__3FDaJ"
    yes_button = By.XPATH, "//button[contains(text(), 'Да')]"
    order_is_ready = By.XPATH, "//div[@class='Order_ModalHeader__3FDaJ' and contains(text(), 'Заказ оформлен')]"
    samokat_logo = By.XPATH, "//a[@class='Header_LogoScooter__3lsAR']"
    home_header = By.XPATH, "//div[@class='Home_Header__iJKdX']"
    yandex_logo = By.XPATH, "//a[contains(@href, 'yandex.ru')]"
    find_button = By.XPATH, "//button[text()='Найти']"

    @allure.step('Нажать на кнопку "Заказать" вверху страницы')
    def click_to_the_top_order_button(self):
        self.click_to_element(self.order_button_up)


    @allure.step('Заполнить "Имя"')
    def add_text_to_name_field(self):
        self.add_text_to_element(self.name_field, Data.order_data_1.get('name'))

    @allure.step('Заполнить "Фамилия"')
    def add_text_to_last_name_field(self):
        self.add_text_to_element(self.last_name_field, Data.order_data_1.get('last_name'))

    @allure.step('Заполнить "Адрес"')
    def add_text_to_address_field(self):
        self.add_text_to_element(self.address_field, Data.order_data_1.get('address'))

    @allure.step('Заполнить "Телефон"')
    def add_text_to_phone_field(self):
        self.add_text_to_element(self.phone_field, Data.order_data_1.get('phone'))

    @allure.step('Заполнить "Метро"')
    def add_text_to_metro_field(self):
        self.add_text_to_element(self.metro_field, Data.order_data_1.get('metro'))

    @allure.step('Выбрать станцию метро')
    def choose_dostoevskaya_station_from_list(self):
        self.find_element_with_wait(self.metro_field).send_keys(Keys.ARROW_DOWN)
        self.find_element_with_wait(self.metro_field).send_keys(Keys.ENTER)

    @allure.step('Подтвердить куки')
    def accept_cookies(self):
        self.click_to_element(self.cookies_button)

    @allure.step('Нажать на кнопку "Далее"')
    def go_to_next_fields(self):
        self.click_to_element(self.next_button)

    @allure.step('Заполнить "Когда привезти самокат"')
    def add_text_to_when_to_bring(self):
        self.add_text_to_element(self.when_to_bring, Data.order_data_2.get('when'))

    @allure.step('Подтвердить дату')
    def approve_date(self):
        self.find_element_with_wait(self.when_to_bring).send_keys(Keys.ENTER)

    @allure.step('Выбрать срок аренды')
    def choose_rental_period(self):
        self.click_to_element(self.rental_period)
        self.click_to_element(self.one_day)

    @allure.step('Выбрать цвет')
    def click_to_checkbox_black(self):
        self.click_to_element(self.checkbox_black)

    @allure.step('Добавить комментарий для курьера')
    def add_text_to_comment_for_courier(self):
        self.add_text_to_element(self.comment_for_courier, Data.order_data_2.get('comment_for_courier'))

    @allure.step('Нажать на кнопку "Заказать"')
    def click_to_order_button_in_about_rent(self):
        self.click_to_element(self.order_button_in_about_rent)

    @allure.step('Нажать на кнопку "Да"')
    def confirm_order(self):
        self.click_to_element(self.yes_button)

    @allure.step('Получить текст об успешном создании заказа')
    def get_text_from_final_window(self):
        return self.get_text_from_element(self.order_is_ready)

    @allure.step('Заполнить "Для кого"')
    def set_who_is_the_scooter_for(self):
        self.add_text_to_name_field()
        self.add_text_to_last_name_field()
        self.add_text_to_address_field()
        self.add_text_to_phone_field()
        self.add_text_to_metro_field()
        self.choose_dostoevskaya_station_from_list()
        self.accept_cookies()
        self.go_to_next_fields()

    @allure.step('Заполнить "Об аренде"')
    def set_about_rent(self):
        self.add_text_to_when_to_bring()
        self.approve_date()
        self.choose_rental_period()
        self.click_to_checkbox_black()
        self.add_text_to_comment_for_courier()
        self.click_to_order_button_in_about_rent()

    @allure.step('Нажать на лого Самоката')
    def click_on_samokat_logo(self):
        self.click_to_element(self.samokat_logo)

    @allure.step('Получить текст с домашней страницы  Самоката')
    def get_text_from_home_header(self):
        return self.get_text_from_element(self.home_header)

    @allure.step('Нажать на лого Яндекса')
    def click_on_yandex_logo(self):
        self.click_to_element(self.yandex_logo)

    @allure.step('Перейти в открывшееся окно')
    def switch_to_another_window(self):
        windows_list = self.driver.window_handles
        self.driver.switch_to.window(windows_list[-1])

    @allure.step('Получить текущий URL')
    def get_current_url(self):
        self.find_element_with_wait(self.find_button)
        return self.driver.current_url
