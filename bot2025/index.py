from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.chrome.options import Options
import time

service = Service("driver/chromedriver.exe")

options = Options()
options.add_argument("--log-level=3")
options.add_experimental_option('excludeSwitches', ['enable-logging'])
options.add_argument("--disable-logging")

bot = webdriver.Chrome(service=service)
bot.get("https://www.mercadolibre.com")
bot.maximize_window()

botonCol=bot.find_element(By.XPATH, '/html/body/nav/ul/li[5]/a')
time.sleep(1)
botonCol.click()
time.sleep(1)
cookies = bot.find_element(By.CSS_SELECTOR, 'body > div:nth-child(1) > div.cookie-consent-banner-opt-out.andes-snackbar-fixed-element > div > div.cookie-consent-banner-opt-out__actions > button.cookie-consent-banner-opt-out__action.cookie-consent-banner-opt-out__action--primary.cookie-consent-banner-opt-out__action--key-accept')
time.sleep(1)
cookies.click()
time.sleep(1)
masTarde= bot.find_element(By.XPATH, '/html/body/div[5]/div/div/div[2]/div/div/div[2]/button[2]')
time.sleep(1)
masTarde.click()

carrousel=bot.find_element(By.CSS_SELECTOR,'#\:R4sde\: > div.andes-carousel-snapped__controls-wrapper > button.andes-carousel-snapped__control.andes-carousel-snapped__control--next.andes-carousel-snapped__control--size-large')
time.sleep(1)
actions= ActionChains(bot)
actions.double_click(carrousel).perform
carrousel.click()
time.sleep(2)

input="Portatiles Lenovo Gamer"
busqueda=bot.find_element(By.XPATH, '/html/body/header/div/div[2]/form/input')
time.sleep(1)
busqueda.click()
time.sleep(1)
busqueda.send_keys(input)
time.sleep(1)

#el bot hace click
busqueda.send_keys(Keys.ENTER)
time.sleep(1)

try:
    descripcion= bot.find_element(By.XPATH,'/html/body/main/div/div[2]/section/div[5]/ol/li[1]/div/div/div/div[2]/h3').text
    print("")
    print(input.upper())
    print("")
    print("el primer computador tiene la siguiente información: " + descripcion)
    print("")
    time.sleep(2)
except NoSuchElementException:
    print("no se pudo encontrar el elemento, reviselo")

bot.save_screenshot('PCSW2025.png')

bot.execute_script("window.scrollTo(0, document.body.scrollHeight);")
time.sleep(1)
bot.execute_script("window.scrollTo(0,0);")
time.sleep(1)
bot.save_screenshot('PCSW20252.png')
time.sleep(1)


mobile_emulation={
    "deviceName":"iPhone X"
}

options = Options()
options.add_experimental_option("mobileEmulation",mobile_emulation)
time.sleep(1)


botMobile=webdriver.Chrome(service=service, options=options)
botMobile.get("https://www.politecnicojic.edu.co")
time.sleep(1)
botMobile.save_screenshot('paginapoli.png')



