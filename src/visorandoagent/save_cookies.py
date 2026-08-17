"""
Script à lancer manuellement une fois pour se connecter à Visorando
et sauvegarder la session (cookies) pour réutilisation automatisée.
"""
import pickle
from pathlib import Path
from selenium import webdriver

COOKIES_PATH = Path(__file__).parent.parent.parent / "visorando_cookies.pkl"

def main():
    driver = webdriver.Chrome()
    driver.get("https://www.visorando.com")

    input(
        "Connecte-toi manuellement dans la fenêtre Chrome qui vient de s'ouvrir "
        "(email ou Google), puis reviens ici et appuie sur Entrée..."
    )

    cookies = driver.get_cookies()
    with open(COOKIES_PATH, "wb") as f:
        pickle.dump(cookies, f)

    print(f"Cookies sauvegardés dans : {COOKIES_PATH}")
    driver.quit()

if __name__ == "__main__":
    main()