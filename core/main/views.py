from django.shortcuts import render, redirect
from .models import Contact
# Create your views here.
def contact(request):

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        Contact.objects.create(name=name, phone=phone, email=email, subject=subject)
        return redirect('contact')
    
    return render(request, 'contact.html', context={
        
    })