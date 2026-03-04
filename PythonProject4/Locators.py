from selenium.webdriver.common.by import By

name1 = (By.ID, 'et_pb_contact_name_0')
message1 = (By.ID, 'et_pb_contact_message_0')
submit1 = (By.XPATH, '//button[@name="et_builder_submit_button"]')
name2 = (By.ID, 'et_pb_contact_name_1')
message2 = (By.ID, 'et_pb_contact_message_1')
submit2 = (By.CSS_SELECTOR, '#et_pb_contact_form_1 > div.et_pb_contact > form > div > button')
fullfill_message1 = (By.CSS_SELECTOR, '#et_pb_contact_form_0 > div.et-pb-contact-message > p')
fullfill_message2 = (By.CSS_SELECTOR, '#et_pb_contact_form_1 > div.et-pb-contact-message > p')