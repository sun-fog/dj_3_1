from django.shortcuts import render, redirect

from . models import Phone


def index(request):
    return redirect('catalog')


def show_catalog(request):
    # Функция принимает GET-параметр sort и сортирует таблицу телефонов
    # по названию или по цене в указанном порядке.
    sort = request.GET.get("sort")
    if sort == 'name':
        phones = Phone.objects.all().order_by('name') # сортировка по названию телефона
    elif sort == 'min_price':
        phones = Phone.objects.order_by('price') # сортировка по возрастанию цены телефона
    else:
        phones = Phone.objects.order_by('-price') # сортировка по убыванию цены телефона
    template = 'catalog.html'
    # Формируем контекст и передаем его в шаблон
    context = {'phones': phones}
    return render(request, template, context)


def show_product(request, slug):
    # Функция принимает GET-параметр slug и выводит информацию о телефоне.
    template = 'product.html'
    if slug:
        if Phone.objects.filter(slug=slug).exists():
            phone = Phone.objects.get(slug=slug)
            # Формируем контекст и передаем его в шаблон
            context = {'phone': phone}
            return render(request, template, context)