from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from django.utils import timezone
from datetime import timedelta
import subprocess

from django.http import StreamingHttpResponse

from .forms import UserRegistrationForm
from .models import UserRegistrationModel, UserImagePredictinModel, LiveSession
from .utility.GetImageStressDetection import ImageExpressionDetect
from .utility.MyClassifier import KNNclassifier


# -------------------------
# Validate Session Helper
# -------------------------
def validate_session(request):
    loginid = request.session.get("loginid")
    token = request.session.get("session_token")

    if not loginid or not token:
        return False

    try:
        session = LiveSession.objects.get(token=token, loginid=loginid, active=True)

        # Expire old sessions (30 mins)
        if session.created_at < timezone.now() - timedelta(minutes=30):
            session.active = False
            session.save()
            return False

        return True

    except LiveSession.DoesNotExist:
        return False


# -------------------------
# Registration
# -------------------------
def UserRegisterActions(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'You have been successfully registered')
            return redirect('UserLogin')
        else:
            messages.error(request, 'Email / Mobile already exists')
    else:
        form = UserRegistrationForm()

    return render(request, 'UserRegistrations.html', {'form': form})


# -------------------------
# Login + Session Token
# -------------------------
def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get('loginname')
        pswd = request.POST.get('pswd')

        try:
            user = UserRegistrationModel.objects.get(loginid=loginid, password=pswd)

            if user.status.lower() != "activated":
                messages.error(request, "Your account is not activated.")
                return render(request, 'UserLogin.html')

            # Store session
            request.session['id'] = user.id
            request.session['loggeduser'] = user.name
            request.session['loginid'] = user.loginid
            request.session['email'] = user.email

            # Create new session token
            session = LiveSession.objects.create(loginid=user.loginid, active=True)
            request.session['session_token'] = str(session.token)

            return redirect('UserHome')

        except UserRegistrationModel.DoesNotExist:
            messages.error(request, "Invalid Login ID or Password")

    return render(request, 'UserLogin.html')


# -------------------------
# User Home
# -------------------------
def UserHome(request):
    if not validate_session(request):
        return redirect("UserLogin")
    return render(request, 'users/UserHome.html')


# -------------------------
# Upload Image Page
# -------------------------
def UploadImageForm(request):
    if not validate_session(request):
        return redirect("UserLogin")

    data = UserImagePredictinModel.objects.filter(loginid=request.session['loginid'])
    return render(request, 'users/UserImageUploadForm.html', {'data': data})


# -------------------------
# Upload Image Action
# -------------------------
def UploadImageAction(request):
    if not validate_session(request):
        return redirect("UserLogin")

    image_file = request.FILES.get('file')

    if not image_file:
        messages.error(request, "No image selected")
        return redirect('UploadImageForm')

    if not image_file.name.endswith('.jpg'):
        messages.error(request, 'Please upload only JPG images')
        return redirect('UploadImageForm')

    fs = FileSystemStorage()
    filename = fs.save(image_file.name, image_file)

    emotion = ImageExpressionDetect().getExpression(filename)

    UserImagePredictinModel.objects.create(
        username=request.session['loggeduser'],
        email=request.session['email'],
        loginid=request.session['loginid'],
        filename=filename,
        emotions=emotion,
        file=filename
    )

    data = UserImagePredictinModel.objects.filter(loginid=request.session['loginid'])
    return render(request, 'users/UserImageUploadForm.html', {'data': data})


# -------------------------
# Emotion Detection for Stored Image
# -------------------------
def UserEmotionsDetect(request):
    if not validate_session(request):
        return redirect("UserLogin")

    imgname = request.GET.get('imgname')

    ImageExpressionDetect().getExpression(imgname)

    data = UserImagePredictinModel.objects.filter(loginid=request.session['loginid'])
    return render(request, 'users/UserImageUploadForm.html', {'data': data})


# -------------------------
# LIVE CAMERA — FIXED STREAMING
# -------------------------
def UserLiveCameDetect(request):
    if not validate_session(request):
        return redirect("UserLogin")

    detector = ImageExpressionDetect()

    # Return video stream as MJPEG
    return StreamingHttpResponse(
        detector.getLiveDetect(),
        content_type='multipart/x-mixed-replace; boundary=frame'
    )


# -------------------------
# Keras Model
# -------------------------
def UserKerasModel(request):
    if not validate_session(request):
        return redirect("UserLogin")

    subprocess.call("python kerasmodel.py --mode display")
    return render(request, 'users/UserLiveHome.html')


# -------------------------
# KNN Results
# -------------------------
def UserKnnResults(request):
    if not validate_session(request):
        return redirect("UserLogin")

    obj = KNNclassifier()
    df, accuracy, classificationerror, sensitivity, Specificity, fsp, precision = obj.getKnnResults()

    df.rename(columns={
        'Target': 'Target',
        'ECG(mV)': 'Time pressure',
        'EMG(mV)': 'Interruption',
        'Foot GSR(mV)': 'Stress',
        'Hand GSR(mV)': 'Physical Demand',
        'HR(bpm)': 'Performance',
        'RESP(mV)': 'Frustration',
    }, inplace=True)

    data = df.to_html()

    return render(request, 'users/UserKnnResults.html', {
        'data': data,
        'accuracy': accuracy,
        'classificationerror': classificationerror,
        'sensitivity': sensitivity,
        "Specificity": Specificity,
        'fsp': fsp,
        'precision': precision,
    })
