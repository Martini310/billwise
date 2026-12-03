from django.db import migrations


def seed(apps, schema_editor):
    Supplier = apps.get_model('base', 'Supplier')
    # Integracja Orange istnieje w kodzie (orange.py), ale nie było rekordu
    # dostawcy, więc Orange nie pojawiał się na liście przy dodawaniu konta.
    Supplier.objects.get_or_create(
        name='Orange',
        defaults={'url': 'https://www.orange.pl'},
    )


def unseed(apps, schema_editor):
    Supplier = apps.get_model('base', 'Supplier')
    Supplier.objects.filter(name='Orange').delete()


class Migration(migrations.Migration):
    dependencies = [
        ('base', '0014_account_imap_server_account_setup_state'),
    ]
    operations = [migrations.RunPython(seed, unseed)]
