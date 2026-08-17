"""
Télécharge le GPX d'une randonnée Visorando en réutilisant une session
sauvegardée par save_cookies.py.
"""
import pickle
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

COOKIES_PATH = Path(__file__).parent.parent.parent / "visorando_cookies.pkl"
DOWNLOAD_DIR = Path(__file__).parent.parent.parent / "downloads"


def build_driver():
    DOWNLOAD_DIR.mkdir(exist_ok=True)

    options = Options()
    prefs = {
        "download.default_directory": str(DOWNLOAD_DIR.resolve()),
        "download.prompt_for_download": False,
        "safebrowsing.enabled": True,
    }
    options.add_experimental_option("prefs", prefs)

    return webdriver.Chrome(options=options)


def load_cookies(driver):
    driver.get("https://www.visorando.com")
    with open(COOKIES_PATH, "rb") as f:
        cookies = pickle.load(f)
    for cookie in cookies:
        cookie.pop("sameSite", None)
        driver.add_cookie(cookie)

def download_gpx(rando_url: str, email: str):
    driver = build_driver()
    wait = WebDriverWait(driver, 15)

    driver.get(rando_url)
    time.sleep(1)

    # Fermer une éventuelle bannière cookies
    try:
        cookie_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Accepter')]")
        cookie_button.click()
        time.sleep(1)
    except Exception:
        pass

    # Cliquer sur le bouton qui ouvre la popup GPX
    gpx_trigger = wait.until(
        EC.presence_of_element_located((By.LINK_TEXT, "Télécharger le GPX"))
    )
    driver.execute_script("arguments[0].click();", gpx_trigger)
    time.sleep(1)

    # Remplir l'email dans la popup
    email_field = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
    )
    email_field.send_keys(email)

    # Cliquer sur le vrai bouton "Télécharger le GPX" DANS la popup
    submit_button = driver.find_element(By.XPATH, "//button[contains(text(), 'Télécharger le GPX')]")
    driver.execute_script("arguments[0].click();", submit_button)

    time.sleep(3)
    driver.quit()
    print(f"GPX envoyé par email à {email} — vérifie ta boîte de réception.")


if __name__ == "__main__":
    RANDO_URL = "https://www.visorando.com/randonnee-refuge-et-lac-de-migouelou-col-et-lac-d-/"
    download_gpx(RANDO_URL, "anaismackow@gmail.com")


