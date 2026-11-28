import mimetypes
import os
from dotenv import load_dotenv
from flask import Flask, redirect, request, url_for
from flask import render_template
import smtplib as smtp
import ssl
from email.message import EmailMessage

load_dotenv()

chave_secreta = os.getenv("PERSONAL_PASSWORD_APP")
email_pessoal = os.getenv("PERSONAL_EMAIL")

app = Flask(__name__)

@app.route("/")
def pagina_inicial():
    return render_template('index.html')

@app.route("/sobre")
def pagina_sobre():
    return render_template('sobre.html')

@app.route("/servicos")
def pagina_servicos():
    return render_template('servicos.html')

@app.route("/contato")
def pagina_contato():
    return render_template('contato.html')

@app.route("/validarformulario", methods=['POST'])
def validacao_envio():
    if request.method == 'POST':
        nome_completo = request.form.get('nome')
        email = request.form.get('email')
        assunto_opcao = request.form.get('assunto')
        texto = request.form.get('msg')
        arquivos = request.files.getlist('arquivos')
        texto_oculto = request.form.get('website')

        if texto_oculto:
            return redirect(url_for('pagina_contato'))

        if not nome_completo or not email or not assunto_opcao or not texto:
            return render_template('contato.html')
        else:
            with smtp.SMTP('smtp.gmail.com', 587) as servidor_email:
                contexto = ssl.create_default_context()
                servidor_email.starttls(context=contexto)

                try:
                    servidor_email.login(email_pessoal, chave_secreta)
                    print("Tudo certo!")
                except smtp.SMTPAuthenticationError:
                    print("Erro na autenticação!")

                destinatario = email_pessoal

                mensagem = EmailMessage()
                mensagem['Subject'] = 'Chamado técnico de TI enviado por ' + nome_completo
                mensagem['From'] = destinatario
                mensagem['To'] = destinatario
                mensagem['Reply-To'] = email
                mensagem.set_content(f'Serviço solicitado: {assunto_opcao} \n\n Problema identificado: {texto}')

                if arquivos:
                    for arquivo in arquivos:

                        if not arquivo.filename:
                            continue

                        arquivo.seek(0)

                        dados = arquivo.read()
                        nome_arquivo = arquivo.filename

                        mime_type, _ = mimetypes.guess_type(nome_arquivo)

                        if mime_type is None or not mime_type.startswith('image/'):
                            continue

                        maintype, subtype = mime_type.split("/", 1)

                        mensagem.add_attachment(dados, maintype=maintype, subtype=subtype, filename=nome_arquivo)

                servidor_email.send_message(mensagem)
    return redirect(url_for('pagina_contato'))

@app.errorhandler(404)
def pagina_erro(_):
    return render_template('erro404.html'), 404

if __name__ == "__main__":
    app.run(debug=True)
