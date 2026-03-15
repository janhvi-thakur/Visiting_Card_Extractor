from django import forms
from .models import BusinessCard

class CardUploadForm(forms.ModelForm):
    class Meta:
        model = BusinessCard
        fields = ["uploaded_image"]
        widgets = {
            "uploaded_image": forms.ClearableFileInput(attrs={"class": "form-control"})
        }
