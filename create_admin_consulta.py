import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'SistemaSaludVida.settings')
django.setup()

from django.contrib.auth.models import User

username = 'admin_consulta'
password = 'consulta_asdf1234'

if not User.objects.filter(username=username).exists():
    User.objects.create_user(username=username, password=password)
    print(f"User '{username}' created successfully.")
else:
    print(f"User '{username}' already exists.")
