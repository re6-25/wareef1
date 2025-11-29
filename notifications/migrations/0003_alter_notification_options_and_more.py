from django.db import migrations, models
class Migration(migrations.Migration):
    dependencies = [
        ('notifications', '0002_alter_notification_project_alter_notification_user'),
    ]
    operations = [
        migrations.AlterModelOptions(
            name='notification',
            options={'ordering': ['-created_at'], 'verbose_name': 'إشعار', 'verbose_name_plural': 'الإشعارات'},
        ),
        migrations.AddField(
            model_name='notification',
            name='notification_type',
            field=models.CharField(choices=[('project', 'مشروع'), ('system', 'نظام'), ('custom', 'مخصص')], default='custom', max_length=20),
        ),
    ]
