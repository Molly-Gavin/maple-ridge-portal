from django.shortcuts import render

# Import the Provider model so we can read providers from the database
from .models import Provider


# Public home page
def home(request):
    return render(request, "pages/home.html")


# Public services page
def services(request):
    # A plain Python list; each service is a dictionary with a name and description
    # These rarely change, so they don't need a database table
    services_list = [
        {"name": "Annual Checkups", "description": "Yearly physical exams for adults and children."},
        {"name": "Sick Visits", "description": "Same day appointments for illness and minor injuries."},
        {"name": "Vaccinations", "description": "Routine shots for all ages, including flu shots each fall."},
        {"name": "Chronic Care", "description": "Ongoing care for conditions such as diabetes and high blood pressure."},
        {"name": "Lab Work", "description": "Blood tests and other lab work done right in our office."},
        {"name": "Telehealth", "description": "Video visits for follow ups and simple concerns."},
    ]
    # The dictionary at the end passes data to the template under the name "services"
    return render(request, "pages/services.html", {"services": services_list})


# Public providers page
def providers(request):
    # Get every provider from the database, sorted by last name
    providers_list = Provider.objects.order_by("last_name")
    return render(request, "pages/providers.html", {"providers": providers_list})