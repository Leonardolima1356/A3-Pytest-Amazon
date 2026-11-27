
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
        / f"ct05_002_{resultado}_{data_hora}.png"
    )

    imagem_salva = navegador.save_screenshot(
        str(caminho_imagem)
    )

    if imagem_salva:
        print(f"\nEvidência salva em: {caminho_imagem}")
    else:
        print("\nNão foi possível salvar a evidência.")


def test_multiplos_produtos_carrinho():

    navegador = webdriver.Chrome()
    espera = WebDriverWait(navegador, 15)

    try:
        navegador.maximize_window()

        # Acessar a Amazon
        navegador.get("https://www.amazon.com.br/")
        time.sleep(2)

        # Pesquisar o primeiro produto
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

        # Selecionar o primeiro produto
        primeiro_produto = espera.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//div[@data-component-type='s-search-result']//h2/a)[1]")
            )
        )

        primeiro_produto.click()

        # Adicionar o primeiro produto ao carrinho
        botao_adicionar = espera.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-button")
            )
        )

        botao_adicionar.click()
        time.sleep(3)

        # Retornar à página inicial
        navegador.get("https://www.amazon.com.br/")

        # Pesquisar o segundo produto
        campo_pesquisa = espera.until(
            EC.presence_of_element_located(
                (By.ID, "twotabsearchtextbox")
            )
        )

        campo_pesquisa.send_keys("Teclado Logitech")

        botao_pesquisar = navegador.find_element(
            By.ID, "nav-search-submit-button"
        )
        botao_pesquisar.click()

        # Selecionar o segundo produto
        segundo_produto = espera.until(
            EC.element_to_be_clickable(
                (By.XPATH, "(//div[@data-component-type='s-search-result']//h2/a)[1]")
            )
        )

        segundo_produto.click()

        # Adicionar o segundo produto ao carrinho
        botao_adicionar = espera.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-button")
            )
        )

        botao_adicionar.click()
        time.sleep(3)

        # Acessar o carrinho
        botao_carrinho = espera.until(
            EC.element_to_be_clickable(
                (By.ID, "nav-cart")
            )
        )

        botao_carrinho.click()

        # Aguardar os produtos do carrinho
        produtos_carrinho = espera.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[@data-item-index]")
            )
        )

        # Verificar a quantidade de produtos
        assert len(produtos_carrinho) >= 2, (
            "O carrinho não apresentou os dois produtos adicionados."
        )

        print("\nOs produtos foram adicionados ao carrinho!")
        print(
            f"Quantidade de produtos encontrados: "
            f"{len(produtos_carrinho)}"
        )

        # Capturar evidência
        capturar_tela(navegador, "sucesso")

    except Exception:
        capturar_tela(navegador, "falha")

        raise

    finally:
        print("\nO navegador será fechado em 5 segundos...")
        time.sleep(5)
        navegador.quit()
