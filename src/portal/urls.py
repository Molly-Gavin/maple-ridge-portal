from django.urls import path

# The dot means "from this same folder"
from . import views

urlpatterns = [
    # http://127.0.0.1:8000/portal/
    path("", views.dashboard, name="dashboard"),
]