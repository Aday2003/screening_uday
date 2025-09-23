class LoginPage:
    un='//*[@id="username"]'
    pw='//*[@id="password"]'
    submit_btn = '//*[@id="submit"]'
    def __init__(self, driver):
        self.driver = driver
    def enter_username(self,input):
        self.driver.find_element('xpath',self.un).send_keys(input)
    def enter_password(self,input):
        self.driver.find_element('xpath',self.pw).send_keys(input)
    def click_submit(self):
        self.driver.find_element('xpath',self.submit_btn).click()

