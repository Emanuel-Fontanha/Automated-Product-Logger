# PASSO A PASSO PARA REGISTRAR PRODUTOS
    # 1. Abrir um browser (escolha pessoal: Google Chrome)
    # 2. Abrir o sistema da empresa
    # 3. Entrar na minha conta
    # 4. Preencher os dados do produto
    # 5. Repetir o passo 4 até a lista de produtos acabar

import pyautogui as pag
import time
import pandas
import sys

pag.PAUSE = 0.5 # aumento de delay entre comandos para evitar gargalos de velocidade

# PASSO 1: ABRIR O BROWSER

pag.press("win")
pag.write("chrome")
pag.press("enter")
time.sleep(2) # delay para evitar gargalo de abertura de browser

# PASSO 2: ABRIR O SISTEMA DA EMPRESA

site = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
pag.write(site)
pag.press("enter")

# PASSO 3: ENTRAR NA MINHA CONTA

# O bloco abaixo localiza o campo do input de email na tela
# Se o encontrar, clica nele
# Se não o encontrar, encerra o script

try:
    input_email = pag.locateOnScreen("./assets/email.png", confidence = 0.9)
except pag.ImageNotFoundException:
    pag.alert(
        text="Botão de login não encontrado.\n" \
        "Encerrando programa.\n\n" \
        "DICA: mantenha a janela do navegador em primeiro plano durante o funcionamento da automação.",
        title="Erro de localização"
    )
    sys.exit(1)
else:
    pag.click(input_email)

pag.write("email_coorporativo@gmail.com")
pag.press("tab")
pag.write("senha_segura")
pag.press("tab")
pag.press("enter")

# PASSO 4: PREENCHER OS DADOS DO PRODUTO 
# Lógica do passo 5 (repetir passo 4) imbutida no loop for
# O bloco abaixo localiza o campo de código do produto na tela
# Se não encontrar, encerra o script

try:
    input_codigo = pag.locateOnScreen("./assets/codigo.png", confidence=0.9)
except pag.ImageNotFoundException:
    pag.alert(
        text="Campo de preenchimento de código do produto não encontrado.\n" \
        "Encerrando programa.\n\n" \
        "DICA: mantenha a janela do navegador em primeiro plano durante o funcionamento da automação.",
        title="Erro de localização"
    )
    sys.exit(1)
else:
    pag.click(input_codigo)

produtos = pandas.read_csv("produtos.csv") # extração do dataframe
pag.PAUSE = 0.1 # redução de delay para aumentar a velocidade de registro

for produto in produtos.index: # usar index para iterar sobre as linhas do dataframe

    pag.click(input_codigo)
    codigo = str(produtos.loc[produto, "codigo"]) # captura o respectivo elemento do produto no dataframe (repete-se para cada campo do produto)
    pag.write(codigo)

    pag.press("tab")
    marca = str(produtos.loc[produto, "marca"])
    pag.write(marca)

    pag.press("tab")
    tipo = str(produtos.loc[produto, "tipo"])
    pag.write(tipo)

    pag.press("tab")
    categoria = str(produtos.loc[produto, "categoria"])
    pag.write(categoria)

    pag.press("tab")
    preco = str(produtos.loc[produto, "preco_unitario"])
    pag.write(preco)

    pag.press("tab")
    custo = str(produtos.loc[produto, "custo"])
    pag.write(custo)

    pag.press("tab")
    obs = produtos.loc[produto, "obs"]
    if not pandas.isna(obs): # verificação de existência de valor em "obs" para tratar campos vazios
        pag.write(str(obs))
    
    pag.press("tab")
    pag.press("enter")
    pag.scroll(1000) # retorna a tela ao topo do site
