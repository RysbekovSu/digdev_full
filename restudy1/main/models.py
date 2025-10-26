from django.contrib.auth.base_user import BaseUserManager, AbstractBaseUser
from django.db import models


class CustomUserManager(BaseUserManager):
    def create_user(self, email, first_name, last_name, id_number, passport_id, bank_card_number, password=None):
        if not email:
            raise ValueError('Email должен быть указан')
        user = self.model(
            email=self.normalize_email(email),
            first_name=first_name,
            last_name=last_name,
            id_number=id_number,
            passport_id=passport_id,
            bank_card_number=bank_card_number,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, first_name, last_name, id_number, passport_id, bank_card_number, password=None):
        user = self.create_user(
            email=email,
            first_name=first_name,
            last_name=last_name,
            id_number=id_number,
            passport_id=passport_id,
            bank_card_number=bank_card_number,
            password=password,
        )
        user.is_admin = True
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user


class User(AbstractBaseUser):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    id_number = models.CharField(max_length=14, unique=True, default='00000000000000', verbose_name='ИНН')
    passport_id = models.CharField(max_length=7, unique=True, default='0000000', verbose_name='ID')
    bank_card_number = models.CharField(max_length=16, unique=True, default='0000000000000000')
    is_active = models.BooleanField(default=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'id_number', 'passport_id', 'bank_card_number']

    objects = CustomUserManager()

    def __str__(self):
        return self.email

    def has_perm(self, perm, obj=None):
        return self.is_superuser

    def has_module_perms(self, app_label):
        return self.is_superuser


class Request(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='requests')
    geoinf0 = models.TextField(blank=True, null=True)
    platenumber = models.TextField(blank=True, null=True)
    typeoffraud = models.TextField(blank=True, null=True)

    photo = models.ImageField(upload_to='main_photos/', null=True)
    actual_plate = models.CharField(max_length=255, blank=True, null=True)  # Геолокация пользователя

    def __str__(self):
        return f"Request by {self.user.email} - {self.id}"


class RequestPhoto(models.Model):
    request = models.ForeignKey(Request, on_delete=models.CASCADE, related_name='photos')
    photo = models.ImageField(upload_to='request_photos/')

    def __str__(self):
        return f"Photo for Request ID {self.request.id}"
