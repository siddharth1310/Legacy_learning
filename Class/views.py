import io
from django.shortcuts import render, redirect
from .models import *
from Class.forms import FeedbackForm
from django.contrib import messages

# Create your views here.
def startpage(request):
    news = New.objects.all()
    return render(request, 'index.html', {'news': news})

def class6(request):
    class6 = Class_6.objects.all()
    return render(request, 'Class_6.html', {'class6': class6})

def class7(request):
    class7 = Class_7.objects.all()
    return render(request, 'Class_7.html', {'class7': class7})

def class8(request):
    class8 = Class_8.objects.all()
    return render(request, 'Class_8.html', {'class8': class8})

def class9(request):
    class9 = Class_9.objects.all()
    return render(request, 'Class_9.html', {'class9': class9})

def class10(request):
    class10 = Class_10.objects.all()
    return render(request, 'Class_10.html', {'class10': class10})

def class11(request):
    class11 = Class_11.objects.all()
    return render(request, 'Class_11.html', {'class11': class11})

def class12(request):
    class12 = Class_12.objects.all()
    return render(request, 'Class_12.html', {'class12': class12})

def videopage(request):
    return render(request, 'video_page.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def feedback_form(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)

        if form.is_valid():
            form.save()
            messages.info(request, 'Message Send, We will contact you shortly')
            return redirect('contact')
    else:
        return redirect('contact')

    