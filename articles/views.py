from django.shortcuts import render, get_object_or_404, redirect
from .models import Article
from .forms import ArticleForm

# Create your views here.

def home(request):
    articles = Article.objects.filter(published=True)
    return render(request, 'articles/home.html', {'articles':articles})

def articles_list(request):
    articles = Article.objects.all()
    return render(request, 'articles/articles_list.html', {'articles': articles})

def create(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = ArticleForm()
    return render(request, 'articles/article_form.html', {'form': form})


def read(request, article_id):
    article = get_object_or_404(Article, id = article_id)
    return render(request, 'articles/read.html', {'article': article})


def update(request, article_id):
    article = get_object_or_404(Article, id = article_id)
    form = ArticleForm(request.POST or None, instance=article)
    if request.method == 'POST':
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('read', article_id=article.id)
    return render(request, 'articles/article_update.html', {'form': form, 'article':article})


def delete(request, article_id):
    article = get_object_or_404(Article, id = article_id)
    if request.method == 'POST':
        article.delete()
        return redirect('home')
    return render(request, 'articles/home.html')
