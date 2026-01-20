from django import forms
from .models import Product
from .models import Category
from .models import Tag

class ProductForm(forms.ModelForm): 
    class Meta:
        model = Product
        fields = ['name', 'description', 'price']

class SearchForm(forms.Form):
    price_list = [("1", "меньше 100"), ("2", "больше 100"), ("?", "рандом")]
    search = forms.CharField(max_length=100, required=False)
    category = forms.ModelChoiceField(queryset=Category.objects.all(), required=False)
    price = forms.ChoiceField(choices=price_list, required=False)
    tags = forms.ModelMultipleChoiceField(queryset=Tag.objects.all(),required=False)