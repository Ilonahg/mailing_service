from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from users.models import User
from mailing.models import Client, Message, Mailing


class Command(BaseCommand):
    help = "Создает группу 'Менеджеры' и назначает ей права из моделей"

    def handle(self, *args, **options):
        group, created = Group.objects.get_or_create(name='Менеджеры')

        models = [User, Client, Message, Mailing]
        for model in models:
            content_type = ContentType.objects.get_for_model(model)
            permissions = Permission.objects.filter(content_type=content_type)
            for perm in permissions:
                if perm.codename in [
                    'view_all_users', 'block_users',
                    'view_all_clients', 'view_all_messages',
                    'view_all_mailings', 'disable_mailings'
                ]:
                    group.permissions.add(perm)

        self.stdout.write(self.style.SUCCESS("✅ Группа 'Менеджеры' успешно создана!"))
