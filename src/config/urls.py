from django.contrib import admin
# include lets each app keep its own urls.py
from django.urls import include, path

urlpatterns = [
    # The admin page you just used
    path("admin/", admin.site.urls),
    # Send everything else to the pages app
    path("", include("pages.urls")),
]