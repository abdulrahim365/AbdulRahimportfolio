from django.shortcuts import render, redirect
from django.contrib import messages
from django.conf import settings
from .models import Project
from .forms import ContactForm

import smtplib
from email.mime.text import MIMEText

def home(request):
    projects = Project.objects.all()[:6]
    form = ContactForm()

    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data['name']
            email = form.cleaned_data['email']
            subject = form.cleaned_data['subject']
            message_body = form.cleaned_data['message']

            full_message = f"Name: {name}\nEmail: {email}\n\nMessage:\n{message_body}"

            try:
                gmail_user = settings.GMAIL_USER
                gmail_password = settings.GMAIL_APP_PASSWORD

                msg = MIMEText(full_message)
                msg['Subject'] = f"Portfolio Contact: {subject}"
                msg['From'] = gmail_user
                msg['To'] = gmail_user

                server = smtplib.SMTP_SSL("smtp.gmail.com", 465)
                server.login(gmail_user, gmail_password)
                server.send_message(msg)
                server.quit()

                messages.success(request, 'Thank you! Your message has been sent successfully.')
                return redirect('home')  

            except Exception as e:
                messages.error(request, f'Sorry, there was a problem sending your message. Error: {str(e)}')



    context = {
        'name': 'ABDUL RAHIM ABDUL RAHAMAN',
        'email': 'abdulrahimdra@gmail.com',
        'location': 'Tamale, Ghana',
        'github': 'https://github.com/abdulrahim365',
        'linkedin': 'https://linkedin.com/in/abdulrahimdra',
        'title': ' IT Support | IT Officer | Systems Administration',
        'projects': projects,
        'form': form,
    }
    return render(request, 'portfolio/home.html', context)


