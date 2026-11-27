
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
        / f"ct06_001_{resultado}_{data_hora}.png"
    )

    imagem_salva = navegador.save_screenshot(
        str(caminho_imagem)
    )

    if imagem_salva:
        print(f"\nEvidência salva em: {caminho_imagem}")
    else:
        print("\nNão foi possível salvar a evidência.")


def test_visualizar_avaliacoes():

    navegador = webdriver.Chrome()
    espera = WebDriverWait(navegador, 15)

    try:
        navegador.maximize_window()

        # Acessar a Amazon
        navegador.get("https://www.amazon.com.br/")
        time.sleep(2)

        # Localizar a barra de pesquisa
        campo_pesquisa = espera.until(
            EC.presence_of_element_located(
                (By.ID, "twotabsearchtextbox")
            )
        )

        # Pesquisar um produto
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
        espera.until(
            EC.presence_of_element_located(
                (By.ID, "productTitle")
            )
        )

        # Localizar a avaliação geral do produto
        avaliacao_geral = espera.until(
            EC.presence_of_element_located(
                (By.ID, "acrPopover")
            )
        )

        assert avaliacao_geral.is_displayed(), (
            "A avaliação geral do produto não foi apresentada."
        )

        # Localizar a quantidade de avaliações
        quantidade_avaliacoes = navegador.find_element(
            By.ID, "acrCustomerReviewText"
        )

        assert quantidade_avaliacoes.is_displayed(), (
            "A quantidade de avaliações não foi apresentada."
        )

        # Acessar a seção de avaliações
        quantidade_avaliacoes.click()

        time.sleep(3)

        print("\nAvaliações do produto acessadas com sucesso!")
        print(
            f"Informação apresentada: "
            f"{quantidade_avaliacoes.text}"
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