from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("Agence", "0008_delete_agencemembre_delete_role"),
    ]

    operations = [
        migrations.RemoveField(
            model_name="user",
            name="sexualite",
        ),
    ]
