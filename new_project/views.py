from django.shortcuts import render,get_object_or_404
from .models import New,Category

def all_new(request):
    all_news=New.objects.filter(status=New.Status.Pulished)
    context={
        'news':all_news
    }
    return render(request, 'news/news.html',context)


def detail(request,id):
    new=get_object_or_404(New,id=id,status=New.Status.Pulished)
    context={
        'new': new
    }
    return render(request,'news/one.html', context)

def home_page_view(request):
    categories=Category.objects.all()
    news=New.objects.filter(status=New.Status.Pulished)
    context={
        'categories':categories,
        'news':news
    }
    return render(request, 'news/home.html',context)
