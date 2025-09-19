from django.shortcuts import render


def index(request):
    return render(request, 'index.html')


def contacts(request):
    title = 'Contact page'

    context = {
        'title': title,
    }



    return render(request, 'contacts.html', context)

def about(requests):
    return render(requests, 'about.html')

def product(requests):
    return render(requests, 'product.html')

def products(requests):
    return render(requests, 'products.html')