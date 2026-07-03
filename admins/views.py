from django.shortcuts import render, redirect
from django.contrib import messages
from users.models import UserRegistrationModel, UserImagePredictinModel
from .utility.AlgorithmExecutions import KNNclassifier
import json


# =======================
# ADMIN LOGIN
# =======================
def AdminLoginCheck(request):
    if request.method == 'POST':
        usrid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')

        if (usrid == 'admin' and pswd == 'admin') or (usrid == 'Admin' and pswd == 'Admin'):
            request.session['adminid'] = usrid
            request.session['adminname'] = usrid
            return redirect('AdminHome')
        else:
            messages.error(request, 'Please Check Your Login Details')

    return render(request, 'AdminLogin.html')


# =======================
# ADMIN HOME
# =======================
def AdminHome(request):
    if not request.session.get("adminid"):
        return redirect("AdminLogin")
    return render(request, 'admins/AdminHome.html')


# =======================
# VIEW REGISTERED USERS
# =======================
def ViewRegisteredUsers(request):
    if not request.session.get("adminid"):
        return redirect("AdminLogin")

    data = UserRegistrationModel.objects.all()
    return render(request, 'admins/RegisteredUsers.html', {'data': data})


# =======================
# ACTIVATE USERS
# =======================
def AdminActivaUsers(request):
    if not request.session.get("adminid"):
        return redirect("AdminLogin")

    uid = request.GET.get('uid')
    if uid:
        UserRegistrationModel.objects.filter(id=uid).update(status='activated')

    data = UserRegistrationModel.objects.all()
    return render(request, 'admins/RegisteredUsers.html', {'data': data})


# =======================
# VIEW ALL STRESS RECORDS
# =======================
def AdminStressDetected(request):
    if not request.session.get("adminid"):
        return redirect("AdminLogin")

    data = UserImagePredictinModel.objects.all()
    return render(request, 'admins/AllUsersStressView.html', {'data': data})


# =======================
#  ADMIN EMOTIONS VIEW (FIXED)
# =======================
def AdminEmotionsDetect(request):
    if not request.session.get("adminid"):
        return redirect("AdminLogin")

    imgname = request.GET.get("imgname")
    image = UserImagePredictinModel.objects.filter(filename=imgname).first()

    emotion = "Not Detected"

    if image and image.emotions:
        try:
            # If emotion stored as JSON
            emo_data = json.loads(image.emotions)
            emotion = max(emo_data, key=emo_data.get)
        except:
            # If stored as plain text
            emotion = image.emotions

    return render(
        request,
        "admins/AdminEmotionsDetect.html",
        {
            "image": image,
            "emotion": emotion
        }
    )


# =======================
# ADMIN KNN RESULTS
# =======================
def AdminKNNResults(request):
    if not request.session.get("adminid"):
        return redirect("AdminLogin")

    obj = KNNclassifier()
    df, accuracy, classificationerror, sensitivity, Specificity, fsp, precision = obj.getKnnResults()

    df.rename(columns={
        'Target': 'Target',
        'ECG(mV)': 'Time pressure',
        'EMG(mV)': 'Interruption',
        'Foot GSR(mV)': 'Stress',
        'Hand GSR(mV)': 'Physical Demand',
        'HR(bpm)': 'Performance',
        'RESP(mV)': 'Frustration'
    }, inplace=True)

    return render(
        request,
        'admins/AdminKnnResults.html',
        {
            'data': df.to_html(),
            'accuracy': accuracy,
            'classificationerror': classificationerror,
            'sensitivity': sensitivity,
            'Specificity': Specificity,
            'fsp': fsp,
            'precision': precision
        }
    )


# =======================
# ADMIN LOGOUT
# =======================
def AdminLogout(request):
    request.session.flush()
    return redirect("AdminLogin")
