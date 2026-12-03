import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

username = os.environ.get("DEPLOY_ADMIN_USERNAME")
email = os.environ.get("DEPLOY_ADMIN_EMAIL")
password = os.environ.get("DEPLOY_ADMIN_PASSWORD")

if not all([username, email, password]):
    raise RuntimeError("Missing deployment administrator environment variables.")

if User.objects.filter(username=username).exists():
    print("Deployment administrator already exists; no changes made.")
else:
    User.objects.create_superuser(
        username=username,
        email=email,
        password=password,
    )
    print("Deployment administrator created successfully.")