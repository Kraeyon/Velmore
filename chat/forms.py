from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from chat.models import InventoryProduct, UserSecurityQuestion


class CustomUserCreationForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=True, help_text='Required.')
    last_name = forms.CharField(max_length=30, required=True, help_text='Required.')
    email = forms.EmailField(max_length=254, required=True, help_text='Required. Enter a valid email address.')
    phone_number = forms.CharField(max_length=50, required=False, help_text='Optional. Your contact number.')
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False, help_text='Optional. Your address.')
    security_question = forms.ChoiceField(choices=UserSecurityQuestion.SECURITY_QUESTIONS, required=True, help_text='Required for password recovery.')
    security_answer = forms.CharField(max_length=255, required=True, help_text='Required. Remember this answer!')

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'phone_number', 'address', 'password1', 'password2')

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError('This username is already taken. Please choose a different one.')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('An account with this email already exists. Please use a different email or try logging in.')
        return email


class InventoryProductForm(forms.ModelForm):
    # Make stockquantity and price optional since we use per-size stock/price
    stockquantity = forms.IntegerField(required=False, initial=0)
    price = forms.DecimalField(required=False, initial=0, decimal_places=2)
    
    class Meta:
        model = InventoryProduct
        fields = ['prod_name', 'prod_description', 'prod_type', 'stockquantity', 'price', 'availability', 'image']
        widgets = {
            'prod_description': forms.Textarea(attrs={'rows': 3, 'class': 'form-input'}),
            'prod_name': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter product name'}),
            'prod_type': forms.TextInput(attrs={'class': 'form-input'}),
            'stockquantity': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0'}),
            'price': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '₱0.00', 'step': '0.01'}),
            'image': forms.FileInput(attrs={'class': 'form-input', 'accept': 'image/*'}),
        }
        labels = {
            'prod_name': 'Product Name',
            'prod_description': 'Description',
            'prod_type': 'Category',
            'stockquantity': 'Stock Quantity',
            'price': 'Selling Price',
            'availability': 'Available',
            'image': 'Product Image',
        }
    
    def clean_stockquantity(self):
        value = self.cleaned_data.get('stockquantity')
        return value if value is not None else 0
    
    def clean_price(self):
        value = self.cleaned_data.get('price')
        return value if value is not None else 0
