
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
        / f"ct07_001_{resultado}_{data_hora}.png"
    )

    imagem_salva = navegador.save_screenshot(
        str(caminho_imagem)
    )

    if imagem_salva:
        print(f"\nEvidência salva em: {caminho_imagem}")
    else:
        print("\nNão foi possível salvar a evidência.")


def test_acesso_cadastro_produto():

    navegador = webdriver.Chrome()
    espera = WebDriverWait(navegador, 20)

    try:
        navegador.maximize_window()

        # Acessar a Amazon
        navegador.get("https://www.amazon.com.br/")
        time.sleep(2)

        # Acessar a área de vendas
        navegador.get("https://www.amazon.com.br/b?node=17877554011")

        time.sleep(3)

        # Localizar informações da página de vendas
        pagina_vendas = espera.until(
            EC.presence_of_element_located(
                (By.TAG_NAME, "body")
            )
        )

        assert pagina_vendas.is_displayed(), (
            "A página de vendas não foi carregada."
        )

        # Procurar opção para iniciar o cadastro de produtos
        botoes_cadastro = navegador.find_elements(
            By.XPATH,
            "//a[contains(translate(text(), "
            "'ABCDEFGHIJKLMNOPQRSTUVWXYZ', "
            "'abcdefghijklmnopqrstuvwxyz'), 'comece')]"
            " | "
            "//a[contains(translate(text(), "
            "'ABCDEFGHIJKLMNOPQRSTUVWXYZ', "
            "'abcdefghijklmnopqrstuvwxyz'), 'vender')]"
            " | "
            "//button[contains(translate(text(), "
            "'ABCDEFGHIJKLMNOPQRSTUVWXYZ', "
            "'abcdefghijklmnopqrstuvwxyz'), 'comece')]"
        )

        print("\nPágina de vendas acessada com sucesso!")

        if botoes_cadastro:
            print("Opção relacionada ao cadastro de vendas encontrada.")

            capturar_tela(navegador, "sucesso")

        else:
            print(
                "A página foi carregada, mas não foi localizada "
                "uma opção de cadastro pelos seletores utilizados."
            )

            capturar_tela(navegador, "falha")

            assert False, "Opção de cadastro não encontrada."

    except Exception:
        capturar_tela(navegador, "falha")

        raise

    finally:
        print("\nO navegador será fechado em 5 segundos...")
        time.sleep(5)
        navegador.quit()
