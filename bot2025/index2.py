from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import logging
import time

logging.basicConfig(
    filename='botPCSW_log.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


service =Service("driver/chromedriver.exe")
options=Options()
options.add_argument("--headless")
options.add_argument("--window-size=1920, 1080")
options.add_argument("--disable-gpu")
options.add_argument("--log-level=3")
options.add_experimental_option('excludeSwitches', ['enable-logging'])



