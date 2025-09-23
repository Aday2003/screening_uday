class HomePage:
    practice_link='//[@id="menu-item-20"]/a'
    logout_link='//*[@id="loop-container"]/div/article/div[2]/div/div/div/a'
    def __init__(self,driver):
        self.driver = driver
    def click_practice(self):
        self.driver.find_element('xpath',self.practice_link).click()
    def click_logout(self):
        self.driver.find_element('xpath',self.logout_link).click()