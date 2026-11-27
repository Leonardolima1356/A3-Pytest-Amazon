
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
        / f"ct05_001_{resultado}_{data_hora}.png"
    )

    imagem_salva = navegador.save_screenshot(
        str(caminho_imagem)
    )

    if imagem_salva:
        print(f"\nEvidência salva em: {caminho_imagem}")
    else:
        print("\nNão foi possível salvar a evidência.")


def test_adicionar_produto_carrinho():

    navegador = webdriver.Chrome()
    espera = WebDriverWait(navegador, 15)

    try:
        navegador.maximize_window()

        # Acessar a Amazon
        navegador.get("https://www.amazon.com.br/")
        time.sleep(2)

        # Pesquisar um produto
        campo_pesquisa = espera.until(
            EC.presence_of_element_located(
                (By.ID, "twotabsearchtextbox")
            )
        )

        campo_pesquisa.send_keys("Mouse Logitech")

        botao_pesquisar = navegador.find_element(
            By.ID, "nav-search-submit-button"
        )
        botao_pesquisar.click()

        # Aguardar os resultados da pesquisa
        primeiro_produto = espera.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//div[@data-component-type='s-search-result']//h2/a)[1]")
            )
        )

        primeiro_produto.click()

        # Aguardar a página do produto
        botao_adicionar = espera.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-button")
            )
        )

        # Adicionar produto ao carrinho
        botao_adicionar.click()

        time.sleep(3)

        # Acessar o carrinho
        botao_carrinho = espera.until(
            EC.element_to_be_clickable(
                (By.ID, "nav-cart")
            )
        )

        botao_carrinho.click()

        # Verificar se o produto foi adicionado
        produto_carrinho = espera.until(
            EC.presence_of_element_located(
                (By.ID, "sc-active-cart")
            )
        )

        assert produto_carrinho.is_displayed(), (
            "O carrinho não apresentou os produtos adicionados."
        )

        print("\nProduto adicionado ao carrinho com sucesso!")

        # Capturar evidência
        capturar_tela(navegador, "sucesso")

    except Exception:
        capturar_tela(navegador, "falha")

        raise

    finally:
        print("\nO navegador será fechado em 5 segundos...")
        time.sleep(5)
        navegador.quit()