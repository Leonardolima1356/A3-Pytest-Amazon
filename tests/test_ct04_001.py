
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
        / f"ct04_001_{resultado}_{data_hora}.png"
    )

    imagem_salva = navegador.save_screenshot(
        str(caminho_imagem)
    )

    if imagem_salva:
        print(f"\nEvidência salva em: {caminho_imagem}")
    else:
        print("\nNão foi possível salvar a evidência.")


def test_filtragem_produtos():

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
        campo_pesquisa.send_keys("Notebook")

        botao_pesquisar = navegador.find_element(
            By.ID, "nav-search-submit-button"
        )
        botao_pesquisar.click()

        # Aguardar os resultados da pesquisa
        espera.until(
            EC.presence_of_element_located(
                (By.XPATH, "//div[@data-component-type='s-search-result']")
            )
        )

        # Localizar o filtro de marca
        filtro_marca = espera.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//span[contains(text(), 'Lenovo')]")
            )
        )

        # Aplicar o filtro
        filtro_marca.click()

        # Aguardar a atualização dos resultados
        time.sleep(3)

        resultados_filtrados = espera.until(
            EC.presence_of_all_elements_located(
                (By.XPATH, "//div[@data-component-type='s-search-result']")
            )
        )

        # Verificar se existem resultados após a filtragem
        assert len(resultados_filtrados) > 0, (
            "Nenhum produto foi encontrado após aplicar o filtro."
        )

        print("\nFiltro aplicado com sucesso!")
        print(
            f"Quantidade de resultados após o filtro: "
            f"{len(resultados_filtrados)}"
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
