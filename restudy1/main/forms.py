from django import forms
from .models import User, Request, RequestPhoto
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model, authenticate
from .models import User
from django.core.exceptions import ValidationError

# Форма для создания и редактирования пользователя
class UserCreationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = get_user_model()
        fields = ['email', 'first_name', 'last_name', 'id_number', 'passport_id', 'bank_card_number', 'password']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password'])
        if commit:
            user.save()
        return user

class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['email', 'first_name', 'last_name', 'id_number', 'passport_id', 'bank_card_number', 'password']

    def clean_id_number(self):
        id_number = self.cleaned_data.get('id_number')
        if len(id_number) != 14 or not id_number.isdigit():
            raise forms.ValidationError("Идентификационный номер должен состоять из 14 цифр.")
        return id_number

    def clean_passport_id(self):
        passport_id = self.cleaned_data.get('passport_id')
        if passport_id is None:
            raise ValidationError('Поле паспорт должно быть заполнено.')
        if len(passport_id) != 7 or not passport_id.isdigit():
            raise forms.ValidationError("ID паспорта должен состоять из 7 цифр.")
        return passport_id

    def clean_bank_card_number(self):
        bank_card_number = self.cleaned_data.get('bank_card_number')
        if len(bank_card_number) != 16 or not bank_card_number.isdigit():
            raise forms.ValidationError("Номер банковской карты должен состоять из 16 цифр.")
        return bank_card_number


class UserLoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(label='Password', widget=forms.PasswordInput)

    def clean_email(self):
        email = self.cleaned_data.get('email')
        try:
            user = get_user_model().objects.get(email=email)
        except get_user_model().DoesNotExist:
            raise forms.ValidationError('Пользователь с таким email не найден.')
        return email

    def clean_password(self):
        password = self.cleaned_data.get('password')
        email = self.cleaned_data.get('email')
        user = authenticate(email=email, password=password)
        if not user:
            raise forms.ValidationError('Неверный пароль.')
        return password
class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User  # Используем модель пользователя
        fields = ['first_name', 'last_name', 'email']
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exclude(id=self.instance.id).exists():
            raise forms.ValidationError('Этот email уже используется.')
        return email

# Форма для профиля

# Форма для запроса
class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['photo', 'geoinf0','platenumber','typeoffraud']


# Форма для фотографии запроса
class RequestPhotoForm(forms.ModelForm):
    class Meta:
        model = RequestPhoto
        fields = ['photo']
