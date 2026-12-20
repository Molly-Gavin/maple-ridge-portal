# Django forms check user input for us, such as required fields and length limits
from django import forms


# Form for a patient starting a new conversation
class NewThreadForm(forms.Form):
    subject = forms.CharField(max_length=200)
    # Textarea makes a large box in place of a one line input
    body = forms.CharField(widget=forms.Textarea(attrs={"rows": 6}))


# Form for replying inside an existing conversation
class ReplyForm(forms.Form):
    body = forms.CharField(widget=forms.Textarea(attrs={"rows": 4}))