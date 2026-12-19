# login_required blocks anyone who is not logged in
from django.contrib.auth.decorators import login_required
from django.shortcuts import render


# The @ line wraps the view: logged out visitors get sent to the login page instead
@login_required
def dashboard(request):
    # request.user is whoever is logged in right now
    # The template uses it to decide what to show
    return render(request, "portal/dashboard.html")