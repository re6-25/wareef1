from django import forms
from .models import TrainingKit
class TrainingKitForm(forms.ModelForm):
    class Meta:
        model = TrainingKit
        fields = ["course", "name", "description", "price", "available", "image"]
