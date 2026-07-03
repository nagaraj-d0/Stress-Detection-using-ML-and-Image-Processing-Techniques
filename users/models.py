from django.db import models
import uuid

# -------------------------------
# User Model
# -------------------------------
class UserRegistrationModel(models.Model):
    name = models.CharField(max_length=100)
    loginid = models.CharField(unique=True, max_length=100)
    password = models.CharField(max_length=100)
    mobile = models.CharField(unique=True, max_length=100)
    email = models.CharField(unique=True, max_length=100)
    locality = models.CharField(max_length=100)
    address = models.CharField(max_length=1000)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    status = models.CharField(max_length=100)

    def __str__(self):
        return self.loginid

    class Meta:
        db_table = 'UserRegistrations'


# -------------------------------
# Image Prediction Model
# -------------------------------
class UserImagePredictinModel(models.Model):
    username = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    loginid = models.CharField(max_length=100)
    filename = models.CharField(max_length=100)
    emotions = models.CharField(max_length=100000)
    file = models.FileField(upload_to='files/')
    cdate = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "UserImageEmotions"

    def __str__(self):
        return self.loginid


# -------------------------------
# Live Session Token Model
# -------------------------------
class LiveSession(models.Model):
    token = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    loginid = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    active = models.BooleanField(default=True)

    class Meta:
        db_table = "UserLiveSession"

    def __str__(self):
        return f"{self.loginid} → {self.token}"
