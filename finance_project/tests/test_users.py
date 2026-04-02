from users.models import User


def create_admin():
    if User.objects.filter(email='admin@gmail.com').exists():
        print('Admin already exists')
        return
    User.objects.create(
        name='Admin',
        email='admin@gmail.com',
        password='admin123',
        role='admin',
        is_active=True
    )
    print('Admin created — email: admin@gmail.com | password: admin123')


import django
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'finance_project.settings')
django.setup()

create_admin()
