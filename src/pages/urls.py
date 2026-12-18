from django.urls import path

# The dot means "from this same folder"
from . import views

# Each path connects a web address to a view
urlpatterns = [
    # http://127.0.0.1:8000/
    path("", views.home, name="home"),
    # http://127.0.0.1:8000/services/
    path("services/", views.services, name="services"),
    # http://127.0.0.1:8000/providers/
    path("providers/", views.providers, name="providers"),
]