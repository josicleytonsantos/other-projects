import os
from dotenv import load_dotenv

# 🔥 Controle do modo (True = usa IA | False = simulado)
USE_AI = False

load_dotenv()

if USE_AI:
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_message(user):
    # 🟢 MODO SEM IA (fallback)
    if not USE_AI:
        if user['saldo'] < 500:
            return f"{user['nome']}, evite gastos e crie uma reserva de emergência."
        elif user['saldo'] < 2000:
            return f"{user['nome']}, comece a investir para crescer seu dinheiro."
        else:
            return f"{user['nome']}, diversifique seus investimentos para maximizar ganhos."

    # 🔵 MODO COM IA
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Você é um especialista financeiro."},
            {"role": "user", "content": f"""
            Cliente: {user['nome']}
            Saldo: {user['saldo']}
            Limite: {user['limite']}

            Gere uma recomendação financeira em até 100 caracteres.
            """}
        ]
    )

    return response.choices[0].message.content