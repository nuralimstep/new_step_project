from django.urls import path

from mainapp.views import index, contacts, about, product, products

app_name = 'mainapp'

urlpatterns = [

    path('', index, name='index'),
    path('contacts/', contacts, name = 'contacts'),
    path('about/', about, name = 'about'),
    path('product/', product, name = 'product'),
    path('products/', products, name = 'products')
]
