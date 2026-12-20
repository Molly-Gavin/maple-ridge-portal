from django.urls import path

from . import views

urlpatterns = [
    # /portal/messages/
    path("", views.inbox, name="inbox"),
    # /portal/messages/new/
    path("new/", views.new_thread, name="new_thread"),
    # /portal/messages/5/ where 5 is the thread's ID; int: means it must be a number
    path("<int:pk>/", views.thread_detail, name="thread_detail"),
]