# Run this with: python init_data.py
# It creates sample products. Ensure DJANGO_SETTINGS_MODULE is set.
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'shopzone_project.settings')
import django
django.setup()
from shopstore.models import Product
Product.objects.all().delete()
Product.objects.create(name='T-Shirt', slug='t-shirt', description='Comfortable cotton tee', price='19.99', inventory=100)
Product.objects.create(name='Mug', slug='mug', description='Ceramic mug', price='9.99', inventory=200)
print('Sample products created')
