# render combines a template with data and sends back an HTML page
from django.shortcuts import render


# Shows the public home page
def home(request):
    return render(request, "pages/home.html")