from django.contrib import admin
# include lets each app keep its own urls.py
from django.urls import include, path

urlpatterns = [
    # The admin page
    path("admin/", admin.site.urls),
    # Django's built in login and logout pages
    path("accounts/", include("django.contrib.auth.urls")),
    # Messaging lives inside the portal; it goes above "portal/" so it gets checked first
    path("portal/messages/", include("messaging.urls")),
    # The portal dashboard
    path("portal/", include("portal.urls")),
    # Everything else goes to the public pages app
    path("", include("pages.urls")),
]