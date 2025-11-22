from django import forms
from .models import Orders

class OrderForm(forms.ModelForm):
    class Meta:
        model = Orders
        fields = '__all__'

        labels = {
            'oid': 'Order ID',
            'fname' : 'First Name',
            'lname' : 'Last Name.' ,
            'price' : 'Price' ,
            'mail' : 'Email ID',
            'addr' : 'Address' ,
        }

        widgets  ={
            'oid' : forms.NumberInput(attrs={'placeholder': '1'}),
            'fname' : forms.TextInput(attrs={'placeholder': 'Pulla'}),
            'lname' : forms.TextInput(attrs={'placeholder': 'Bhagya'}),
            'price' : forms.NumberInput(attrs={'placeholder': '30000'}),
            'mail' : forms.EmailInput(attrs={'placeholder': 'Bhagya@example.com'}),
            'addr' : forms.Textarea(attrs={'placeholder': 'Madanapalli'}),
        }