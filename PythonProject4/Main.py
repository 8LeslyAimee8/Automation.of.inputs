from lib2to3.pgen2 import driver
from selenium import webdriver
import Data
import Methods


class TestPage:
    @classmethod
    def setup_class(cls):
        cls.driver = webdriver.Chrome()
        cls.driver.get(Data.Base_url)
        cls.driver.maximize_window()
        cls.driver.implicitly_wait(5)

    def test_1_name(self):
        name1 = Data.name1
        click = Methods.UltimatedQA(self.driver)
        click.name1click(driver)
        click.name1(driver)
        assert click.get_name1() == name1

    def test_2_name(self):
        name2 = Data.name2
        click = Methods.UltimatedQA(self.driver)
        click.name2click()
        click.name2(driver)
        assert click.get_name2() == name2

    def test_message1(self):
        message1 = Data.message1
        click = Methods.UltimatedQA(self.driver)
        click.click_message1()
        click.send_message1(driver)
        assert click.get_message1() == message1

    def test_message2(self):
        message2 = Data.message2
        click = Methods.UltimatedQA(self.driver)
        click.click_message2(driver)
        click.full_message2(driver)
        assert click.get_message2() == message2

    def test_send_full_messages(self):
        click = Methods.UltimatedQA(self.driver)
        click.click_submit1()
        assert click.all_field() == 'Make sure you fill in all required fields.'

    def test_send_full_messages2(self):
        click = Methods.UltimatedQA(self.driver)
        click.click_submit2()
        assert click.all_field2() == 'Make sure you fill in all required fields.'



    @classmethod
    def teardown_class(cls):
        cls.driver.quit()


