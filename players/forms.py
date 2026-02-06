from django import forms

from .models import Player


class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ["name", "role", "price", "phone", "photo"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "Your name"}),
            "phone": forms.TextInput(attrs={"placeholder": "Phone number"}),
            "photo": forms.ClearableFileInput(attrs={"accept": "image/*"}),
        }

