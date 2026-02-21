from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm

# Create your views here.

def contact_view(request):
	if request.method == 'POST':
		form = ContactForm(request.POST)
		if form.is_valid():
			name = form.cleaned_data['name']
			email = form.cleaned_data['email']
			message = form.cleaned_data['message']
			send_mail(
				subject=f'Message from {name}',
				message=message,
				from_email=settings.EMAIL_HOST_USER,
				recipient_list=['sahooajayaaks12345@gmail.com', 'satyaprakashsahoo394@gmail.com'],
				fail_silently=False,
			)
			return redirect('success')
	else:
		form = ContactForm()
	return render(request, 'contact.html', {'form': form})

def success_view(request):
	return render(request, 'success.html')