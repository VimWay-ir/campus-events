from django.db import migrations


def promote_admin_willie(apps, schema_editor):
    User = apps.get_model("accounts", "User")
    database = schema_editor.connection.alias

    User.objects.using(database).filter(username="Admin_Willie").update(
        role="ADMIN",
        is_staff=True,
        is_superuser=True,
    )


class Migration(migrations.Migration):

    dependencies = [
        ("accounts", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(
            promote_admin_willie,
            migrations.RunPython.noop,
        ),
    ]
