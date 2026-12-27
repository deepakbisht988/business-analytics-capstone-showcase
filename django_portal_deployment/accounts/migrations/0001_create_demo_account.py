import os

from django.conf import settings
from django.contrib.auth.hashers import make_password
from django.db import migrations


def create_demo_account(apps, schema_editor):
    password = os.environ.get("DEMO_ACCOUNT_PASSWORD")

    if not password:
        raise RuntimeError(
            "DEMO_ACCOUNT_PASSWORD must be configured before migrations run."
        )

    User = apps.get_model("auth", "User")

    defaults = {
        "password": make_password(password),
        "is_active": True,
        "is_staff": False,
        "is_superuser": False,
    }

    User.objects.using(schema_editor.connection.alias).update_or_create(
        username="admec_capstone",
        defaults=defaults,
    )


class Migration(migrations.Migration):

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.RunPython(
            create_demo_account,
            reverse_code=migrations.RunPython.noop,
        ),
    ]
