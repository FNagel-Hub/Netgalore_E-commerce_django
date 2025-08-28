from django.shortcuts import render

from store.models import Product

def frontpage(request):
    """
    Render the homepage of the Netgalore application.
    """
    products = Product.objects.filter(status=Product.ACTIVE)[0:6]  # Fetch the first 6 products
    return render(request, "core/frontpage.html", {
        "products": products
    })

def about(request):
    """
    Render the about page of the Netgalore application.
    """
    return render(request, "core/about.html")
