class Practice:
    test_login_page='//*[@id="loop-container"]/div/article/div[2]/div[1]/div[1]/p/a'
    test_exception='//*[@id="loop-container"]/div/article/div[2]/div[2]/div[1]/p/a'
    def __init__(self,driver):
        self.driver=driver
    def click_testloginpage(self):
        self.driver.find_element('xpath',self.test_login_page).click()
    def click_testexception(self):
        self.driver.find_element('xpath',self.test_exception).click()