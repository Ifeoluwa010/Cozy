from django.shortcuts import redirect, render
from .forms import ConsultationForm
from django.core.mail import send_mail
from django.contrib import messages
from django.conf import settings

# Create your views here.
def cozyy(request): 
    return render(request, 'index.html')

def AboutUs(request): 
    return render(request, 'About.html' )

def Living_room(request): 
    return render(request, 'Living_room.html')

def Kitchen(request): 
    return render(request, 'Kitchen.html' )

def Contact(request): 
    if request.method == 'POST':
        form = ConsultationForm(request.POST)
        if form.is_valid():
            full_name = form.cleaned_data['full_name']
            email = form.cleaned_data['email']
            project_type = form.cleaned_data['project_type']
            vision = form.cleaned_data['vision']
            
            try:
                subject = f"New Consultation Request from {full_name}"
                message = f"Name: {full_name}\nEmail: {email}\nProject Type: {project_type}\nVision:\n{vision}"
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.EMAIL_HOST_USER],
                    fail_silently=False,
                )
                messages.success(request, 'Your consultation request has been sent successfully!')
                return redirect('contact') 
            except:
                messages.error(request, 'There was an error sending your consultation request. Please try again.')

    else:
        form = ConsultationForm()
        
    return render(request, 'Contact.html', {'form': form}) 
