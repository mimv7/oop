import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class Test_1():
    def test_select_product(self):
        options = Options()
        options.add_argument("--guest")
        options.add_argument('--disable-blink-features=AutomationControlled')
        driver = webdriver.Chrome(options=options)
        # 1. Настройка браузера
        base_url = 'https://www.saucedemo.com/'
        driver.get(base_url)
        driver.maximize_window()
        time.sleep(10)
        print('start test')

        login_standard_user = 'standard_user'
        password_all = 'secret_sauce'
        user_name = WebDriverWait(driver,30).until(EC.element_to_be_clickable(('id', 'user-name')))
        user_name.send_keys(login_standard_user)
        print('enter username')
        password = WebDriverWait(driver,30).until(EC.element_to_be_clickable(('id', 'password')))
        password.send_keys(password_all)
        print('enter password')
        button_login = WebDriverWait(driver,30).until(EC.element_to_be_clickable(('id', 'login-button')))
        button_login.click()  # клик по кнопке
        print('click button')
        url_inventory = 'https://www.saucedemo.com/inventory.html'
        get_url_inventory = driver.current_url
        print(get_url_inventory)
        assert url_inventory == get_url_inventory, \
            f"Ожидался URL {url_inventory}, но открылся {get_url_inventory}"
        print('ok')

        select_product = WebDriverWait(driver,30).until(EC.element_to_be_clickable(('xpath', '//span[@class="title"]')))
        select_product.click()
        print('select product')

        shopping_cart_container = WebDriverWait(driver,30).until(EC.element_to_be_clickable(('xpath', '//*[@id="header_container"]')))
        shopping_cart_container.click()
        print('click shopping cart')

        success_test = WebDriverWait(driver,30).until(EC.element_to_be_clickable(('xpath', '//span[@class="title"]')))
        value_success_test =success_test.text
        print(value_success_test)

        assert  value_success_test == 'Products'
        print('test success!!!')
#WebDriverWait(driver,30).until(EC.element_to_be_clickable(('id', 'login-button')))

test = Test_1()
test.test_select_product()