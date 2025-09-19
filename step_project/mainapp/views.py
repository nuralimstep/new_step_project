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
    title = 'Product page'

    context = {
        'title' : title
    }


    return render(requests, 'product.html', context)

def products(requests):
    return render(requests, 'products.html')