import Locators
import Data
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

class UltimatedQA:
    def __init__(self, driver):
        self.driver = driver

    def name1click(self,driver):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(Locators.name1))
        self.driver.find_element(*Locators.name1).click()

    def name1(self,name1):
        self.driver.find_element(*Locators.name1).send_keys(Data.name1)

    def get_name1(self):
        return self.driver.find_element(*Locators.name1).get_property('value')

    def name2click(self):
        WebDriverWait(self.driver, 10).until(expected_conditions.element_to_be_clickable(Locators.name2))
        self.driver.find_element(*Locators.name2).click()

    def name2(self, name2):
        self.driver.find_element(*Locators.name2).send_keys(Data.name2)

    def get_name2(self):
        return self.driver.find_element(*Locators.name2).get_property('value')

    def click_message1(self):
        self.driver.find_element(*Locators.message1).click()

    def send_message1(self, message1):
        self.driver.find_element(*Locators.message1).send_keys(Data.message1)

    def get_message1(self):
        return self.driver.find_element(*Locators.message1).get_property('value')

    def click_submit1(self):
        self.driver.find_element(*Locators.submit1).click()

    def all_field(self):
        text1 = WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(Locators.fullfill_message1))
        return text1.text

    def click_message2(self, message2):
        self.driver.find_element(*Locators.message2).click()

    def full_message2(self, message2):
        self.driver.find_element(*Locators.message2).send_keys(Data.message2)

    def get_message2(self):
        return self.driver.find_element(*Locators.message2).get_property('value')

    def click_submit2(self):
        self.driver.find_element(*Locators.submit2).click()

    def all_field2(self):
        text2= WebDriverWait(self.driver, 10).until(expected_conditions.visibility_of_element_located(Locators.fullfill_message2))
        return text2.text


