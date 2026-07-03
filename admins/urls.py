from django.urls import path
from . import views

urlpatterns = [
    path("AdminLoginCheck/", views.AdminLoginCheck),
    path("AdminHome/", views.AdminHome),
    path("ViewRegisteredUsers/", views.ViewRegisteredUsers),
    path("AdminActivaUsers/", views.AdminActivaUsers),
    path("AdminStressDetected/", views.AdminStressDetected),
    path("AdminEmotionsDetect/", views.AdminEmotionsDetect),  
    path("AdminKNNResults/", views.AdminKNNResults),
]
