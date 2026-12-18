from django.urls import path

# The dot means "from this same folder"
from . import views

# Each path connects a web address to a view
urlpatterns = [
    # The empty string means the main address: http://127.0.0.1:8000/
    path("", views.home, name="home"),
]