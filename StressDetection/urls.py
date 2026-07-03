from django.contrib import admin
from django.urls import path
from StressDetection import views as mainView
from users import views as usr
from admins import views as admins
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Common
    path("", mainView.index, name="index"),
    path("index/", mainView.index, name="index"),
    path("logout/", mainView.logout, name="logout"),

    # Login pages
    path("UserLogin/", mainView.UserLogin, name="UserLogin"),
    path("AdminLogin/", mainView.AdminLogin, name="AdminLogin"),
    path("UserRegister/", mainView.UserRegister, name="UserRegister"),

    # User actions
    path("UserRegisterActions/", usr.UserRegisterActions, name="UserRegisterActions"),
    path("UserLoginCheck/", usr.UserLoginCheck, name="UserLoginCheck"),
    path("UserHome/", usr.UserHome, name="UserHome"),
    path("UploadImageForm/", usr.UploadImageForm, name="UploadImageForm"),
    path("UploadImageAction/", usr.UploadImageAction, name="UploadImageAction"),
    path("UserEmotionsDetect/", usr.UserEmotionsDetect, name="UserEmotionsDetect"),
    path("UserLiveCameDetect/", usr.UserLiveCameDetect, name="UserLiveCameDetect"),
    path("UserKerasModel/", usr.UserKerasModel, name="UserKerasModel"),
    path("UserKnnResults/", usr.UserKnnResults, name="UserKnnResults"),

    # Admin actions ✅ FIXED
    path("AdminLoginCheck/", admins.AdminLoginCheck, name="AdminLoginCheck"),
    path("AdminHome/", admins.AdminHome, name="AdminHome"),
    path("ViewRegisteredUsers/", admins.ViewRegisteredUsers, name="ViewRegisteredUsers"),
    path("AdminActivaUsers/", admins.AdminActivaUsers, name="AdminActivaUsers"),
    path("AdminStressDetected/", admins.AdminStressDetected, name="AdminStressDetected"),
    path("AdminEmotionsDetect/", admins.AdminEmotionsDetect, name="AdminEmotionsDetect"),
    path("AdminKNNResults/", admins.AdminKNNResults, name="AdminKNNResults"),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
