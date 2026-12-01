"""
Environment for Behave Testing
"""
from os import getenv
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

WAIT_SECONDS = int(getenv('WAIT_SECONDS', '30'))
BASE_URL = getenv('BASE_URL', 'http://localhost:8080')
DRIVER = getenv('DRIVER', 'firefox').lower()
BRAVE_PATH = getenv(
    'BRAVE_PATH', '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser')


def before_all(context):
    """ Executed once before all tests """
    context.base_url = BASE_URL
    context.wait_seconds = WAIT_SECONDS
    if 'chrome' in DRIVER or 'brave' in DRIVER:
        context.driver = get_chrome()
    else:
        context.driver = get_firefox()
    context.driver.implicitly_wait(context.wait_seconds)
    context.config.setup_logging()


def after_all(context):
    """ Executed after all tests """
    if hasattr(context, 'driver') and context.driver:
        context.driver.quit()


def get_chrome():
    """Creates a headless Chrome/Brave driver"""
    options = webdriver.ChromeOptions()
    options.binary_location = BRAVE_PATH
    options.add_argument("--no-sandbox")
    options.add_argument("--headless")
    service = Service(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=options)


def get_firefox():
    """Creates a headless Firefox driver"""
    options = webdriver.FirefoxOptions()
    options.add_argument("--headless")
    return webdriver.Firefox(options=options)
