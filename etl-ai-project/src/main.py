import os
from extract import extract_data
from transform import generate_message
from load import save_data

def run_pipeline():
    # 🔥 Caminho dinâmico (correto)
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(BASE_DIR, 'data', 'clientes.csv')

    users = extract_data(file_path)

    for user in users:
        message = generate_message(user)
        user['mensagem'] = message

    output_path = os.path.join(BASE_DIR, 'data', 'output.csv')
    save_data(users, output_path)

if __name__ == "__main__":
    run_pipeline()