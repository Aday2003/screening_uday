from LOGINPAGE import LoginPage
from HOMEPAGE import HomePage
from PRACTICEPAGE import Practice
def test_case(setup):
    driver = setup
    driver.get(r'https://practicetestautomation.com/practice-test-login/')
    L= LoginPage(driver)
    L.enter_username('student')
    L.enter_password('Password123')
    L.click_submit()
    H= HomePage(driver)
    H.click_practice_link()
    P= Practice(driver)
    P.click_testexception()

