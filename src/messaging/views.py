# messages shows one time notes like "Your message was sent." on the next page
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import NewThreadForm, ReplyForm
from .models import Message, Thread


# List of conversations
@login_required
def inbox(request):
    if request.user.is_clinic_staff:
        # Staff see every conversation
        threads = Thread.objects.all()
    else:
        # Patients see only their own; filter is like a WHERE clause in SQL
        threads = Thread.objects.filter(patient=request.user)
    return render(request, "messaging/inbox.html", {"threads": threads})


# Patient starts a new conversation
@login_required
def new_thread(request):
    # Only patients start conversations; send anyone else back to the inbox
    if not request.user.is_patient:
        return redirect("inbox")

    # POST means the form was submitted
    if request.method == "POST":
        # Fill the form with what the user typed
        form = NewThreadForm(request.POST)

        # is_valid checks the rules in forms.py (required, max length)
        if form.is_valid():
            # cleaned_data holds the checked values
            thread = Thread.objects.create(
                patient=request.user,
                subject=form.cleaned_data["subject"],
            )
            Message.objects.create(
                thread=thread,
                sender=request.user,
                body=form.cleaned_data["body"],
            )
            # Save a one time note to show on the next page
            messages.success(request, "Your message was sent. Your care team usually replies within one business day.")
            # Redirect after a successful POST so a page refresh can't send it twice
            return redirect("thread_detail", pk=thread.pk)
    else:
        # GET means the page was just opened, so show an empty form
        form = NewThreadForm()

    return render(request, "messaging/new_thread.html", {"form": form})


# One conversation, with a reply box
@login_required
def thread_detail(request, pk):
    # pk is the thread's ID number from the web address
    # get_object_or_404 shows a "Not Found" page if the ID doesn't exist
    thread = get_object_or_404(Thread, pk=pk)

    # Security rule: patients may only open their own threads
    # We show "Not Found" here too, so a patient can't tell whether another person's thread exists
    if not request.user.is_clinic_staff and thread.patient != request.user:
        raise Http404

    if request.method == "POST":
        form = ReplyForm(request.POST)
        if form.is_valid():
            Message.objects.create(
                thread=thread,
                sender=request.user,
                body=form.cleaned_data["body"],
            )
            # Saving the thread updates updated_at, which moves it to the top of the inbox
            thread.save()
            # Save a one time note to show on the next page
            messages.success(request, "Your reply was sent.")
            return redirect("thread_detail", pk=thread.pk)
    else:
        form = ReplyForm()

    return render(request, "messaging/thread_detail.html", {"thread": thread, "form": form})