-Desafio Técnico – Dev Python JR-

Automação do RPA Challenge utilizando Python + Playwright

-Sobre o Projeto-

Este projeto foi desenvolvido como parte do desafio técnico da Reyab Tech para a vaga de Desenvolvedor Python Júnior.

O objetivo é automatizar o desafio do site RPA Challenge, executando todas as etapas necessárias de forma totalmente automática:

- Baixar o arquivo Excel disponibilizado pelo site

- Ler os dados da planilha utilizando OpenPyXL

- Preencher automaticamente os formulários usando Playwright

- Extrair o tempo total de conclusão informado pelo site

- Medir o tempo local de execução (para comparação)

- Tecnologias Utilizadas

- Python 3

- Playwright — Automação de navegação e interação Web

- OpenPyXL — Leitura e manipulação de arquivos .xlsx

- ConfigParser — Leitura do config.ini

- Regex & Time — Extração e medição de tempo

- Como Executar -

1. Instale as dependências:
pip install playwright openpyxl
playwright install

2. Crie o arquivo config.ini na raiz do projeto:
[DEFAULT]
url = https://rpachallenge.com/

3. Execute o script:
python main.py


- O navegador será aberto automaticamente e permanecerá aberto ao final da execução.
Basta fechá-lo manualmente quando desejar encerrar o script.

- Estrutura do Projeto
- rpa-challenge/
├── challenge.xlsx          # Arquivo Excel baixado automaticamente
├── main.py                 # Script principal
├── config.ini              # Configuração da URL
└── README.md               # Documentação

- Funcionalidades Principais -

✔ Download automático do Excel (caso não exista)
✔ Leitura dinâmica de todas as linhas da planilha
✔ Preenchimento automatizado dos formulários do desafio
✔ Envio das informações em cada rodada
✔ Extração do tempo exibido pelo site (via regex)
✔ Cálculo do tempo total executado localmente
✔ Log informativo de cada envio realizado

- Estrutura do Código -

O script segue uma abordagem modular, separando responsabilidades de forma clara:

ler_config() – Lê a URL do site a partir do config.ini

baixar_excel() – Baixa o Excel usando Playwright

preencher_formulario() – Preenche e envia os dados do Excel

extrair_tempo() – Extrai o tempo final usando regex

main() – Gerencia todo o fluxo da automação

- Resultado Final -

Ao concluir o desafio, o script exibe:

- Tempo extraído do site (em milissegundos)

- Tempo total de execução local

- Registro de cada linha enviada com sucesso

- Possíveis Melhorias Futuras

Adicionar logs estruturados com logging

Implementar tratamento de exceções e tentativas automáticas (retry)

Parametrizar seletores e caminhos via arquivo de configuração

Criar versão assíncrona usando async_playwright



- Autor -

Gabriel Luiz Batista Passos
📧 gabrielluiz.passos@gmail.com