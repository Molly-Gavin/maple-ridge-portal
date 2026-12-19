from django.contrib import admin
# include lets each app keep its own urls.py
from django.urls import include, path

urlpatterns = [
    # The admin page
    path("admin/", admin.site.urls),
    # Django's built in login and logout pages: /accounts/login/ and /accounts/logout/
    path("accounts/", include("django.contrib.auth.urls")),
    # The portal app: everything under /portal/
    path("portal/", include("portal.urls")),
    # Everything else goes to the public pages app
    path("", include("pages.urls")),
]