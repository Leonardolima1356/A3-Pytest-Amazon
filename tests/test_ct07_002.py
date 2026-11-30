import time
from datetime import datetime
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def capturar_tela(navegador, resultado):

    # Salvar evidência
    pasta_raiz = Path(__file__).resolve().parent.parent
    pasta_evidencias = pasta_raiz / "evidencias"
    pasta_evidencias.mkdir(parents=True, exist_ok=True)

    data_hora = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    caminho_imagem = (
        pasta_evidencias
        / f"ct07_002_{resultado}_{data_hora}.png"
    )

    imagem_salva = navegador.save_screenshot(
        str(caminho_imagem)
    )

    if imagem_salva:
        print(f"\nEvidência salva em: {caminho_imagem}")
    else:
        print("\nNão foi possível salvar a evidência.")


def test_criar_lista_sem_nome():

    navegador = webdriver.Chrome()
    espera = WebDriverWait(navegador, 20)

    try:
        navegador.maximize_window()

        navegador.get("https://www.amazon.com.br/")
        time.sleep(2)

        # Acessar a conta
        botao_login = navegador.find_element(
            By.ID, "nav-link-accountList"
        )
        botao_login.click()

        campo_usuario = navegador.find_element(
            By.ID, "ap_email_login"
        )
        campo_usuario.send_keys("unicuritibaaula3flavio@hotmail.com")

        botao_email = navegador.find_element(
            By.ID, "continue"
        )
        botao_email.click()
        time.sleep(2)

        # Preenche a senha
        campo_senha = navegador.find_element(
            By.ID, "ap_password"
        )
        campo_senha.send_keys("A3flavio1!")

        botao_entrar = navegador.find_element(
            By.ID, "signInSubmit"
        )
        botao_entrar.click()
        time.sleep(2)

        # Acessar as listas
        botao_login2 = espera.until(
            EC.element_to_be_clickable(
                (By.ID, "nav-link-accountList")
            )
        )
        botao_login2.click()
        time.sleep(2)

        botao_lista = espera.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//a[contains(@href, '/hz/wishlist/ls/')]"
            ))
        )
        botao_lista.click()
        time.sleep(3)

        # Tentar criar uma lista sem nome
        botao_criar_lista = espera.until(
            EC.element_to_be_clickable(
                (By.ID, "createList")
            )
        )
        botao_criar_lista.click()
        time.sleep(2)

        # Limpar o nome gerado automaticamente
        campo_nome = espera.until(
            EC.visibility_of_element_located(
                (By.ID, "text")
            )
        )
        campo_nome.clear()
        time.sleep(2)

       # Tentar salvar a lista sem nome
        botao_salvar = espera.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//input[@aria-labelledby='lists-desktop-create-list-label']"
            ))
        )

        botao_salvar.click()
        time.sleep(3)

        # Verificar se o sistema impediu a criação
        if campo_nome.get_attribute("required") is not None:
            print("\nInsira um nome para a lista.")

        capturar_tela(navegador, "sucesso")

    except Exception:
        capturar_tela(navegador, "falha")
        raise

    finally:
        print("\nO navegador será fechado em 5 segundos...")
        time.sleep(5)
        navegador.quit()