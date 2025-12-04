import requests
from requests.auth import HTTPBasicAuth

BASE_URL = 'http://127.0.0.1:8000/datos'
AUTH = HTTPBasicAuth('admin_consulta', 'consulta_asdf1234')

def test_medicos_list():
    print("Testing /medicos_list/...")
    response = requests.get(f'{BASE_URL}/medicos_list/', auth=AUTH)
    if response.status_code == 200:
        print("SUCCESS: Medicos list retrieved.")
        print(response.json())
    else:
        print(f"FAILED: Status code {response.status_code}")
        print(response.text)

def test_pacientes_list():
    print("\nTesting /pacientes_list/...")
    response = requests.get(f'{BASE_URL}/pacientes_list/', auth=AUTH)
    if response.status_code == 200:
        print("SUCCESS: Pacientes list retrieved.")
        print(response.json())
    else:
        print(f"FAILED: Status code {response.status_code}")
        print(response.text)

def test_citas_list():
    print("\nTesting /citas_list/ (Public)...")
    response = requests.get(f'{BASE_URL}/citas_list/')
    if response.status_code == 200:
        print("SUCCESS: Citas list retrieved.")
        print(response.json())
    else:
        print(f"FAILED: Status code {response.status_code}")
        print(response.text)

if __name__ == '__main__':
    try:
        test_medicos_list()
        test_pacientes_list()
        test_citas_list()
    except Exception as e:
        print(f"An error occurred: {e}")
        print("Make sure the server is running: python manage.py runserver")
