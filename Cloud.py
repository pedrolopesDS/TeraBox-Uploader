from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
from pathlib import Path

AZUL = '\033[94m'
RESET = '\033[0m'

print("\033[94m"+r"""
  _____              _                      
 |_   _|__ _ __ __ _| |__   _____  __       
   | |/ _ \ '__/ _` | '_ \ / _ \ \/ /       
   | |  __/ | | (_| | |_) | (_) >  <        
  _|_|\___|_| _\__,_|_.__/ \___/_/\_\       
 | | | |_ __ | | ___   __ _  __| | ___ _ __ 
 | | | | '_ \| |/ _ \ / _` |/ _` |/ _ \ '__|
 | |_| | |_) | | (_) | (_| | (_| |  __/ |   
  \___/| .__/|_|\___/ \__,_|\__,_|\___|_|   
       |_|                                  
""" + "\033[0m")

pasta = Path(__file__).resolve().parent.parent / 'backups'

def selecionar_backup():
    arquivos = [arquivo for arquivo in pasta.iterdir() if arquivo.is_file()]
    arquivos_ordenados = sorted(arquivos, key=lambda f: f.stat().st_mtime, reverse=True)
    print("\033[1m Backups disponíveis: \033[0m")
    for n, arquivo in enumerate(arquivos_ordenados):
        print(f"[{n}] - {arquivo.name}")

    print("-" * 30) # Apenas uma linha para separar visualmente
    entrada = input("\033[1m Digite o número do backup que deseja selecionar: \033[0m")

    try:
        indice_escolhido = int(entrada)
        arquivo_selecionado = arquivos_ordenados[indice_escolhido]
        caminho_completo = arquivo_selecionado.absolute()
        return str(caminho_completo) # O 'str' garante que vai sair como um texto perfeito

    except ValueError:
        print("\nErro: Você não digitou um número válido!")
    except IndexError:
        print("\nErro: O número digitado não está na lista!")

def enviar_com_selenium(caminho_arquivo):
    if not os.path.exists(caminho_arquivo):
        print(f"Erro: Arquivo '{caminho_arquivo}' não encontrado. Verifique o caminho!")
        return

    print("\nCarregando Configurações ...")
    chrome_options = Options()
    
    ##chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--disable-gpu")
    
    pasta_sessao = os.path.abspath("./sessao_terabox_selenium")
    chrome_options.add_argument(f"user-data-dir={pasta_sessao}")

    try:
        print("Iniciando o navegador...")
        driver = webdriver.Chrome(options=chrome_options)
        driver.maximize_window()

        driver.get("https://www.terabox.com/main")

        input("Pressione ENTER para começar o upload...")
        file_input = driver.find_element(By.XPATH, "//input[@type='file']")
        
        print(f"\nUpload: {caminho_arquivo}")
        file_input.send_keys(caminho_arquivo)
        
        print("☁️   UPLOAD EM ANDAMENTO...")
        
        monitor = WebDriverWait(driver, 18000)
        
        monitor.until(
            EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Concluído') or contains(text(), 'concluído') or contains(text(), 'Completed')]"))
        )
        
        print("\nUPLOAD FINALIZADO COM SUCESSO!")
        time.sleep(5) 

    except Exception as e:
        print(f"\nOcorreu um erro ou o tempo limite foi atingido: {e}")
        
    finally:
        print("Fechando o navegador automaticamente...")
        try:
            driver.quit()
        except:
            pass

MEU_ARQUIVO = selecionar_backup()

enviar_com_selenium(MEU_ARQUIVO)
