import csv
from django.core.management.base import BaseCommand
from sales.models import *

class Command(BaseCommand):
    help = 'Load sales data from CSV'

    def handle(self, *args, **kwargs):
        self.stdout.write('Начинаю загрузку данных...')

        with open('Sales.csv', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for i, r in enumerate(reader, start=1):

                country, _ = Country.objects.get_or_create(
                    name=r['Country']
                )

                state, _ = State.objects.get_or_create(
                    name=r['State'],
                    country=country
                )

                cat, _ = ProductCategory.objects.get_or_create(
                    name=r['Product_Category']
                )

                subcat, _ = SubCategory.objects.get_or_create(
                    name=r['Sub_Category'],
                    category=cat
                )

                product, _ = Product.objects.get_or_create(
                    name=r['Product'],
                    subcategory=subcat,
                    unit_cost=float(r['Unit_Cost']),
                    unit_price=float(r['Unit_Price'])
                )

                customer, _ = Customer.objects.get_or_create(
                    age=int(r['Customer_Age']),
                    age_group=r['Age_Group'],
                    gender=r['Customer_Gender']
                )

                Sale.objects.create(
                    date=r['Date'],
                    state=state,
                    product=product,
                    customer=customer,
                    quantity=int(r['Order_Quantity']),
                    cost=float(r['Cost']),
                    revenue=float(r['Revenue']),
                    profit=float(r['Profit'])
                )


                if i % 1000 == 0:
                    self.stdout.write(f'Загружено {i} строк')

        self.stdout.write(self.style.SUCCESS('Загрузка данных завершена'))
