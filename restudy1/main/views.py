from django.contrib.auth import login, authenticate, get_user_model

from .forms import RequestForm, RequestPhotoForm, UserRegistrationForm, UserLoginForm, UserUpdateForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Request, RequestPhoto
from .forms import RequestForm
from django.contrib import messages
# Путь к сохраненной модели

def map(request):
    return render(request, 'main/try1 (2).html')  # Страница с кнопкой для создания запроса

@login_required
def create_request_view(request):
    if request.method == 'POST':
        # Создаем новый запрос
        user = request.user
        new_request = Request.objects.create(user=user)

        # Переход на страницу редактирования после создания запроса
        return redirect('edit_request', request_id=new_request.id)

    return render(request, 'main/index.html')  # Страница с кнопкой для создания запроса

@login_required
def edit_request_view(request, request_id):
    try:
        # Получаем запрос по ID
        request_instance = Request.objects.get(id=request_id, user=request.user)
    except Request.DoesNotExist:
        return HttpResponse("Запрос не найден", status=404)

    # Обработка POST-запросов для редактирования и работы с фотографиями
    if request.method == 'POST':
        # Обработка сохранения запроса
        if 'save' in request.POST:
            request_form = RequestForm(request.POST, request.FILES, instance=request_instance)
            if request_form.is_valid():
                request_form.save()
            else:
                print(request_form.errors)  # Вывод ошибок формы в консоль
            return redirect('main')  # Перенаправляем на страницу списка запросов


        # Обработка удаления запроса
        elif 'delete_request' in request.POST:
            # Удаляем запрос и все связанные с ним фотографии
            request_instance.delete()
            return redirect('main')  # Перенаправляем на страницу списка запросов

        # Обработка загрузки новой фотографии
        if 'upload_photo' in request.POST:
                new_photo = request.FILES.get('photo')
                if new_photo:
                    # Создаем новый объект фотографии
                    photo = RequestPhoto(photo=new_photo, request=request_instance)
                    photo.save()
                    # Возвращаемся на редактирование запроса
                    return redirect('edit_request', request_id=request_instance.id)

        # Обработка сохранения новой фотографии
        elif 'save_photo' in request.POST:
            photo_id = request.POST.get('save_photo')
            try:
                photo = RequestPhoto.objects.get(id=photo_id, request=request_instance)
                # Получаем новую фотографию
                new_photo = request.FILES.get(f'new_photo_{photo_id}')
                if new_photo:
                    # Заменяем старую фотографию на новую
                    photo.photo = new_photo
                    photo.save()

            except RequestPhoto.DoesNotExist:
                return HttpResponse("Фотография не найдена", status=404)

        # Обработка удаления фотографии
        elif 'delete_photo' in request.POST:
            photo_id = request.POST.get('delete_photo')
            try:
                photo = RequestPhoto.objects.get(id=photo_id, request=request_instance)
                # Удаляем фотографию
                photo.delete()

            except RequestPhoto.DoesNotExist:
                return HttpResponse("Фотография не найдена", status=404)

        return redirect('edit_request', request_id=request_instance.id)

    else:
        # Получаем форму для редактирования запроса
        request_form = RequestForm(instance=request_instance)

    return render(request, 'main/edit_request.html', {
        'request_form': request_form,
        'request_instance': request_instance
    })



def register_view(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.backend = 'django.contrib.auth.backends.ModelBackend'
            login(request, user)
            messages.success(request, 'Вы успешно зарегистрированы!')
            return redirect('main')
        else:
            messages.error(request, 'Ошибка регистрации. Пожалуйста, исправьте ошибки ниже.')
    else:
        form = UserRegistrationForm()

    return render(request, 'main/register.html', {'form': form})



def login_view(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = authenticate(request, email=email, password=password)

            if user is not None:
                login(request, user)
                return redirect('main')
            else:
                form.add_error(None, 'Ошибка аутентификации. Попробуйте снова.')
    else:
        form = UserLoginForm()

    return render(request, 'main/login.html', {'form': form})




@login_required
def profile_view(request):
    user = request.user
    applications = Request.objects.filter(user=user)


    # Создание формы ля обновления личной информации
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=user)
        if form.is_valid():
            form.save()  # Сохраняем изменения
            return redirect('profile')  # Перенаправление на профиль
    else:
        form = UserUpdateForm(instance=user)  # Заполнение формы текущими данными пользователя

    context = {
        'user': user,
        'applications': applications,
        'form': form,  # Передаем форму в контекст
    }

    return render(request, 'main/profile.html', context)
