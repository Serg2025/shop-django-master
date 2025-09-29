from django.shortcuts import render
from django.core.mail import send_mail, BadHeaderError
from users.models import User

def contact(request):
    success = False
    error = False

    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        phone_number = request.POST['phone_number']
        message = request.POST['message']

        if name and email and phone_number and message:
            subject = f"Сообщение с сайта"
            full_message = f"От: {name} <{email}>\n\n{message}"

            if send_mail(subject, full_message, email, ['z1tra@yandex.ru'], fail_silently=True):
                success = True
            else:
                error = True
        else:
            error = True

    return render(request, 'contacts/contact.html', {
        'success': success,
        'error': error,
    })

