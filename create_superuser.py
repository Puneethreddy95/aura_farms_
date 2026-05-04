import os
import sys
import django
from django.contrib.auth.models import User

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'aura_farms.settings')
django.setup()

username = input("Username: ")
email = input("Email address: ")
password = input("Password: ")
password_confirm = input("Password (again): ")

if password != password_confirm:
    print("Passwords do not match!")
    sys.exit(1)

try:
    User.objects.create_superuser(username, email, password)
    print(f"Superuser '{username}' created successfully!")
except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
