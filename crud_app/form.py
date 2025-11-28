from django import  forms
from . models import Item

class ItemForm(forms.ModelForm):
    class Meta:
        # fields=[__all__]
        model = Item
        fields=['name', 'description', 'price', 'quantity']