import csv
from .models import SellerInfo, Product

with open('mock_data.csv', newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        SellerInfo.objects.create(
            user=row[''],
            email=row['email'],
            city=row['city'],
            price=row['price']
        )