from playwright.sync_api import sync_playwright
from openpyxl import load_workbook
from configparser import ConfigParser
import os
import time
import re


def ler_config():
    """Lê a URL do site a partir do arquivo config.ini"""
    config = ConfigParser()
    config.read("config.ini")
    return config["DEFAULT"]["url"]


def baixar_excel(page, path):
    """Baixa o arquivo Excel se ele não existir"""
    if not os.path.exists(path):
        print(" Baixando arquivo challenge.xlsx ...")
        page.wait_for_selector("text=Download Excel")
        with page.expect_download() as download_info:
            page.locator("text=Download Excel").click()
        download = download_info.value
        os.makedirs(os.path.dirname(path), exist_ok=True)
        download.save_as(path)
        print(f" Arquivo salvo em: {os.path.abspath(path)}")
    else:
        print(" Arquivo challenge.xlsx já existe, pulando download.")


def preencher_formulario(page, ws):
    """Preenche os formulários do desafio com os dados do Excel"""
    for row in ws.iter_rows(min_row=2, max_row=11, max_col=7, values_only=True):
        first_name, last_name, company_name, role_company, address, email, phone_number = row

        # Preenche os campos
        page.locator('input[ng-reflect-name="labelFirstName"]').fill(str(first_name))
        page.locator('input[ng-reflect-name="labelLastName"]').fill(str(last_name))
        page.locator('input[ng-reflect-name="labelCompanyName"]').fill(str(company_name))
        page.locator('input[ng-reflect-name="labelRole"]').fill(str(role_company))
        page.locator('input[ng-reflect-name="labelAddress"]').fill(str(address))
        page.locator('input[ng-reflect-name="labelEmail"]').fill(str(email))
        page.locator('input[ng-reflect-name="labelPhone"]').fill(str(phone_number))

        # Envia o formulário
        page.locator('input[type="submit"]').click()
        print(f" Enviado: {first_name} {last_name}")
        time.sleep(0.1)


def extrair_tempo(resultado):
    """Extrai o tempo em milissegundos usando regex"""
    match = re.search(r"(\d+)\s*milliseconds", resultado)
    if match:
        return match.group(1)
    return None


def main():
    excel_path = "./rpa-challenge/challenge.xlsx"
    url = ler_config()

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(url)

        # Faz o download do Excel se necessário
        baixar_excel(page, excel_path)

        # Abre o Excel
        wb = load_workbook(excel_path)
        ws = wb.active

        # Inicia o desafio
        page.locator("button").click()
        inicio = time.time()

        preencher_formulario(page, ws)

        # Aguarda resultado
        page.wait_for_selector(".message2", timeout=10000)
        resultado = page.locator(".message2").inner_text()

        fim = time.time()
        tempo_site = extrair_tempo(resultado)
        tempo_execucao = round((fim - inicio) * 1000, 2)

        print("\n Desafio concluído!")
        print(f" Tempo extraído do site: {tempo_site} ms")
        print(f" Tempo total de execução (medido localmente): {tempo_execucao} ms")

        print("\n Navegador permanecerá aberto. Feche manualmente quando quiser.")
        input("Pressione ENTER para encerrar o script e fechar o navegador...")


if __name__ == "__main__":
    main()
