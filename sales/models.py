from django.db import models

# 1. Страна
class Country(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


# 2. Регион
class State(models.Model):
    name = models.CharField(max_length=100)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.name} ({self.country})"


# 3. Категория товара
class ProductCategory(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


# 4. Подкатегория
class SubCategory(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(ProductCategory, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


# 5. Товар
class Product(models.Model):
    name = models.CharField(max_length=150)
    subcategory = models.ForeignKey(SubCategory, on_delete=models.CASCADE)
    unit_cost = models.FloatField()
    unit_price = models.FloatField()

    def __str__(self):
        return self.name


# 6. Клиент
class Customer(models.Model):
    age = models.IntegerField()
    age_group = models.CharField(max_length=50)
    gender = models.CharField(max_length=1)

    def __str__(self):
        return f"{self.gender}, {self.age}"


# 7. Продажа (факт)
class Sale(models.Model):
    date = models.DateField()
    state = models.ForeignKey(State, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)

    quantity = models.IntegerField()
    cost = models.FloatField()
    revenue = models.FloatField()
    profit = models.FloatField()

    def __str__(self):
        return f"{self.date} - {self.product}"
