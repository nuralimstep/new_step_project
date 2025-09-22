from django.shortcuts import render


#--------------main page controller ----------------
def index(request):
    title = 'main page'

    context = {
        'title' : title
    }
    return render(request, 'index.html', context)


#--------------contact page controller ----------------

def contacts(request):
    title = 'Contact page'

    context = {
        'title': title,
    }
    return render(request, 'contacts.html', context)

#--------------about page controller----------------

def about(requests):
    title = 'about us'

    context = {
        'title': title
    }
    return render(requests, 'about.html', context)

#--------------a product page controller ----------------

def product(requests):
    title = 'Product page'

    context = {
        'title' : title
    }


    return render(requests, 'product.html', context)


#--------------products page controller ----------------

def products(requests):
    title = 'products page'

    context = {
        'title': title
    }
    return render(requests, 'products.html', context)


