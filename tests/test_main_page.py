from data import Data
import pytest
import allure


class TestMainPage:

    @pytest.mark.parametrize('question_number, expected_result', [
        (0, Data.text_0),
        (1, Data.text_1),
        (2, Data.text_2),
        (3, Data.text_3),
        (4, Data.text_4),
        (5, Data.text_5),
        (6, Data.text_6),
        (7, Data.text_7),
    ])
    @allure.title('Нажать на вопрос {question_number}')
    @allure.description('При нажатии на стрелочку, открывается соответствующий текст')
    def test_click_to_element(self, main_page, question_number, expected_result):
        main_page.go_to_url()
        main_page.scroll_to_question()
        main_page.click_at_the_question(question_number)
        actual_result = main_page.get_text_from_question(question_number)
        assert expected_result == actual_result
