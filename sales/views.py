from django.shortcuts import render
from django.db.models import Sum
from .models import *


def index(request):

    countries_count = Country.objects.count()
    states_count = State.objects.count()
    sales_count = Sale.objects.count()
    total_revenue = Sale.objects.aggregate(
        Sum('revenue')
    )['revenue__sum']


    countries = Country.objects.all()


    revenue_by_country = list(
        Sale.objects
        .values('state__country__name')
        .annotate(total=Sum('revenue'))
        .order_by('state__country__name')
    )


    profit_by_category = list(
        Sale.objects
        .values('product__subcategory__category__name')
        .annotate(total=Sum('profit'))
        .order_by('product__subcategory__category__name')
    )


    sales_sample = (
        Sale.objects
        .select_related(
            'state__country',
            'product'
        )
        .order_by('-date')[:10]
    )

    context = {
        'countries_count': countries_count,
        'states_count': states_count,
        'sales_count': sales_count,
        'total_revenue': total_revenue,

        'countries': countries,
        'revenue_by_country': revenue_by_country,
        'profit_by_category': profit_by_category,


        'sales_sample': sales_sample,
    }

    return render(
        request,
        'index.jinja2',
        context,
        using='jinja2'
    )
