from django import forms
from .models import LostItem

class LostItemForm(forms.ModelForm):
    class Meta:
        model = LostItem
        fields = ['title', 'description', 'image', 'location', 'contact_info']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'contact_info': forms.TextInput(attrs={'placeholder': 'Your contact information'}),
        }

class ClaimItemForm(forms.Form):
    item_id = forms.IntegerField(widget=forms.HiddenInput())
    claimant_name = forms.CharField(max_length=100)
    claimant_contact = forms.CharField(max_length=100)