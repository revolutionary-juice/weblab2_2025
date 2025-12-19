from django.contrib import admin
from .models import (
    Country,
    State,
    ProductCategory,
    SubCategory,
    Product,
    Customer,
    Sale
)

admin.site.register(Country)
admin.site.register(State)
admin.site.register(ProductCategory)
admin.site.register(SubCategory)
admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Sale)
