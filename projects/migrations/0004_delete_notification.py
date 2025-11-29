from django.db import migrations
class Migration(migrations.Migration):
    dependencies = [
        ('projects', '0003_alter_category_options_alter_notification_options_and_more'),
    ]
    operations = [
        migrations.DeleteModel(
            name='Notification',
        ),
    ]
