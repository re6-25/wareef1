import accounts.models
from django.db import migrations
class Migration(migrations.Migration):
    dependencies = [
        ('accounts', '0002_add_work_certificate'),
    ]
    operations = [
        migrations.AlterModelManagers(
            name='customuser',
            managers=[
                ('objects', accounts.models.CustomUserManager()),
            ],
        ),
    ]
