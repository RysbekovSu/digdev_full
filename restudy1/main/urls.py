
from django.urls import path
from . import views

urlpatterns = [
    path('index/', views.create_request_view, name='main'),
    path('create_request/', views.create_request_view, name='create_request'),
    path('map/', views.map, name='map'),
    path('', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile_view, name='profile'),
    path('edit_request/<int:request_id>/', views.edit_request_view, name='edit_request'),
]
