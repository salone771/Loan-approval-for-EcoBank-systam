from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, LoanApplication

# Signup Form
class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    phone = forms.CharField(required=True)
    dob = forms.DateField(required=True, widget=forms.DateInput(attrs={'type': 'date'}))
    address = forms.CharField(required=True)

    class Meta:
        model = CustomUser
        fields = ('username', 'email', 'phone', 'dob', 'address', 'password1', 'password2')


# Loan Application Form
class LoanApplicationForm(forms.ModelForm):
    class Meta:
        model = LoanApplication
        fields = ['marital_status', 'education', 'employment_status', 'loan_amount', 'income']
