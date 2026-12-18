from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('create/', views.create, name='create'),
    path('read/<int:article_id>', views.read, name='read'),
    path('edit/<int:article_id>', views.update, name='update'),
    path('delete/<int:article_id>', views.delete, name='delete'),
    path('articles_list/', views.articles_list, name='articles_list')
]