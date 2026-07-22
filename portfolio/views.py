from django.shortcuts import render, redirect
from django.contrib import  messages
# from mouseinfo import position

from .models import *
from .forms import ContactForms
# Create your views here.
    
def index(request):
    profile_top = Profile.objects.filter(position='top')
    profile_button = Profile.objects.filter(position='bottom')

    context = {
        'SkillsRigth': SkillsRight.objects.all(),
        'SkillsLeft': SkillsLeft.objects.all(),
        'experience': Experience.objects.all(),
        'profiles_top': profile_top,
        'profiles_bottom': profile_button,

        'portfolio' : Portfolio.objects.all()

    }

    return render(request, 'pages/index.html', context)

def contact(request):
    if request.method == "POST":
        outword = ContactForms(request.POST, request.FILES)
        if outword.is_valid():
            messages.success(request, 'Message Success ✅')
            outword.save()
            return redirect('contact')


    context ={
        'outword' : ContactForms()
    }
    return render(request, 'pages/contact.html', context)


