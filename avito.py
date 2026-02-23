from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service


service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.implicitly_wait(10)

driver.get('https://www.avito.ru/omsk/kvartiry/sdam/na_dlitelnyy_srok/1-komnatnye-ASgBAgICA0SSA8gQ8AeQUswIjlk?f=ASgBAQICA0SSA8gQ8AeQUswIjlkBQNL7DjSG6~MCgOvjAoLr4wI&localPriority=1&s=104')
apartments = [el for el in driver.find_elements('xpath', "//div[@data-marker='item']")][8:]

for apartment in apartments:
    title = apartment.find_element("xpath", ".//a[@data-marker='item-title']").text
    price = apartment.find_element("xpath", ".//p[@data-marker='item-price']").text
    params = apartment.find_element("xpath", ".//p[@data-marker='item-specific-params']").text
    address = apartment.find_element("xpath", ".//div[@data-marker='item-address']").text
    date = apartment.find_element("xpath", ".//p[@data-marker='item-date']").text
    link = apartment.find_element("xpath", ".//a[@itemprop='url']").get_attribute('href')

    print(f"Площадь, этаж: {title}")
    print(f"Цена: {price}")
    print(f"Залог/комиссия/ЖКУ: {params}")
    print(f"Адрес: {address}")
    print(f"Дата: {date}")
    print(f"Смотреть: {link}")
    print()
