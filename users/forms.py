from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(label="Email", max_length=255, required=True)
    password1 = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput,
        
    )
    password2 = forms.CharField(
        label="Повторите пароль",
        widget = forms.PasswordInput,
    )

    class Meta:
        model = User
        fields = ['username', 'email']

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Пользователь с таким email уже существует.")
        return email