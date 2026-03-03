from groq import Groq
from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse


app = Flask(__name__)
memoria = {}

@app.route("/bot", methods=['POST'])
def bot():
    numero_usuario = request.values.get('From', '')
    msg_usuario = request.values.get('Body', '')

    if numero_usuario not in memoria:
        memoria[numero_usuario] = []

    # Mantendo o formato de lista para o histórico
    memoria[numero_usuario].append({"role": "user", "content": msg_usuario})
    contexto = memoria[numero_usuario][-4:]

    try:
        # O modelo Llama 3 é excelente e a cota no Groq é alta
        response = client_ia.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "Você é um vendedor de aplicações web, mobile e softwera beckend da loja do Anderson, seja educado e ofereça nossos serviços de informática"}
            ] + contexto
        )
        resposta_ia = response.choices[0].message.content
        memoria[numero_usuario].append({"role": "assistant", "content": resposta_ia})

    except Exception as e:
        print(f"ERRO NO GROQ: {e}")
        resposta_ia = "Estou processando... tente mandar um 'Oi' novamente."

    twiml_resp = MessagingResponse()
    twiml_resp.message(resposta_ia)
    return str(twiml_resp)

if __name__ == "__main__":
    app.run(port=5000)