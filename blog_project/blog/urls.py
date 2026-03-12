# blog/urls.py
from django.urls import path
from . import views

app_name = 'blog'  # <--- 添加这行，定义命名空间

urlpatterns = [
    path('', views.article_list, name='article_list'),
    # ... 其他路径
    path('create/', views.create_article, name='create_article'),
    path('article/<int:article_id>/edit/', views.edit_article, name='edit_article'),
    path('article/<int:article_id>/delete/', views.delete_article, name='delete_article'),
]