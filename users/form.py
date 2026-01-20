from django import forms

class RegisterForm(forms.Form):
    username = forms.CharField(max_length=150, min_length=2, label='Username')
    password = forms.CharField(max_length=100, min_length=2, label='Password')
    confirm_password = forms.CharField(max_length=100, label='Confirm Password')

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        return cleaned_data

class LoginForm(forms.Form):
    username = forms.CharField(max_length=150, min_length=2, label='Username')
    password = forms.CharField(widget=forms.PasswordInput, max_length=100, min_length=2, label='Password')

