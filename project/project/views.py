from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib.flatpages.models import FlatPage

def home_view(request):
    # Пользовательские данные (п. 6)
    context = {
        'title': 'Главная',
        'user_name': request.user.username if request.user.is_authenticated else 'Гость',
        'custom_data': ['Django особен', 'Bootstrap стили', 'Статика загружена'],  # Пример массива
    }
    return render(request, 'home.html', context)

def about_view(request):
    # Для flatpage-я (п. 2-3) — контент будет из админки
    try:
        flatpage = FlatPage.objects.get(url='/about/')
        return render(request, 'about.html', {'flatpage': flatpage})
    except FlatPage.DoesNotExist:
        return render(request, 'about.html', {'flatpage': None})

def contact_view(request):
    context = {
        'title': 'Контакты',
        'message': 'Свяжитесь с нами!',
    }
    return render(request, 'contact.html', context)

@login_required  # Только для вошедших (п. 4)
def admin_only_page(request):
    if not request.user.is_superuser:
        return HttpResponseForbidden("Только для администраторов.")
    context = {
        'title': 'Админ Страница',
        'message': f'Привет, {request.user.username}! Вы админ.',
    }
    return render(request, 'admin_page.html', context)