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


def test_adicionar_dois_produtos():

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

        # Pesquisar produtos
        campo_pesquisa = espera.until(
            EC.presence_of_element_located(
                (By.ID, "twotabsearchtextbox")
            )
        )

        campo_pesquisa.send_keys("Notebook")

        botao_pesquisar = navegador.find_element(
            By.ID, "nav-search-submit-button"
        )
        botao_pesquisar.click()

        # Aguardar os resultados da pesquisa
        espera.until(
            EC.presence_of_element_located(
                (By.ID, "s-refinements")
            )
        )

        produtos = espera.until(
            EC.presence_of_all_elements_located((
                By.XPATH,
                "//div[@data-component-type='s-search-result' "
                "and @data-asin]"
            ))
        )

        if len(produtos) < 2:
            raise Exception(
                "Não foram encontrados dois produtos na pesquisa."
            )

        # Localizar o produto
        produto = espera.until(
            EC.presence_of_element_located((
                By.XPATH,
                "//div[@cel_widget_id='MAIN-SEARCH_RESULTS-6']"
            ))
        )
        
        # Abrir o produto
        link_produto = produto.find_element(
                By.XPATH,
                    ".//h2/ancestor::a"
            )
        
        link_produto.click()

        # Adicionar o primeiro produto ao carrinho
        botao_carrinho = espera.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-button")
            )
        )

        botao_carrinho.click()
        time.sleep(3)

        # Voltar para a pesquisa
        navegador.get(
            "https://www.amazon.com.br/s?k=Notebook"
        )

        espera.until(
            EC.presence_of_element_located(
                (By.ID, "s-refinements")
            )
        )

        produtos = espera.until(
            EC.presence_of_all_elements_located((
                By.XPATH,
                "//div[@data-component-type='s-search-result' "
                "and @data-asin]"
            ))
        )

        if len(produtos) < 2:
            raise Exception(
                "Não foi possível localizar outro produto."
            )

        # Localizar segundo produto
        produto = espera.until(
                EC.presence_of_element_located((
                    By.XPATH,
                    "//div[@cel_widget_id='MAIN-SEARCH_RESULTS-5']"
                ))
            )
        
        # Abrir o produto
        link_produto = produto.find_element(
                By.XPATH,
                ".//h2/ancestor::a"
            )
        
        link_produto.click()

        # Adicionar o segundo produto ao carrinho
        botao_carrinho = espera.until(
            EC.element_to_be_clickable(
                (By.ID, "add-to-cart-button")
            )
        )

        botao_carrinho.click()
        time.sleep(3)

        # Acessar o carrinho
        navegador.get(
            "https://www.amazon.com.br/gp/cart/view.html"
        )

        espera.until(
            EC.presence_of_element_located(
                (By.ID, "sc-active-cart")
            )
        )

        capturar_tela(navegador, "sucesso")

    except Exception:
        capturar_tela(navegador, "falha")
        raise

    finally:
        print("\nO navegador será fechado em 5 segundos...")
        time.sleep(5)
        navegador.quit()