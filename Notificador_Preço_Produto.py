import requests
from bs4 import BeautifulSoup
import time
import smtplib
from email.mime.text import MIMEText

url = "https://www.mercadolivre.com.br/galaxy-buds-core-preto/p/MLB58315694?pdp_filters=item_id%3AMLB5751439100&matt_tool=38524122#origin=share&sid=share&wid=MLB5751439100&action=copy"

headers = {
    "User-Agent": "Mozilla/5.0"
}
# CONFIGURAÇÕES EMAIL
email_remetente = "email@gmail.com"
#Senha gerada em - Senhas de App Google
senha_app = "zxie daww azyt zygs"
email_destino = "email@gmail.com"
preco_desejado = 285.0
def enviar_email(valor):

    assunto = "PREÇO BAIXOU!"

    corpo = f"""
O produto abaixou de preço!

Preço atual: R$ {valor}

Link:
{url}
"""

    msg = MIMEText(corpo)
    msg["Subject"] = assunto
    msg["From"] = email_remetente
    msg["To"] = email_destino
    servidor = smtplib.SMTP("smtp.gmail.com", 587)
    servidor.starttls()
    servidor.login(email_remetente, senha_app)
    servidor.sendmail(
        email_remetente,
        email_destino,
        msg.as_string()
    )
    servidor.quit()
    print("Email enviado!")

while True:
    # baixar html da página
    pagina = requests.get(url, headers=headers)
    soup = BeautifulSoup(pagina.text, "html.parser")
    # capturar preço produto
    preco = soup.find("span", class_="andes-money-amount__fraction")
    print(preco.text)
    # converter para numero
    valor = preco.text
    valor = valor.replace("R$", "")
    valor = valor.replace(".", "")
    valor = valor.replace(",", ".")
    valor = float(valor)
    print(valor)
    # criação alerta 
    preco_desejado = 285.0
    if valor <= preco_desejado:
        print("PRECO BAIXOU!")
        enviar_email(valor)
        break
    else:
        print("Ainda caro.")
    time.sleep(3600)