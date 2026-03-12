# blog/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Article, Category, Tag

@login_required
def create_article(request):
    if request.method == 'POST':
        # 处理表单提交
        article = Article.objects.create(
            title=request.POST['title'],
            content=request.POST['content'],
            author=request.user,
            category_id=request.POST.get('category')
        )
        if tags := request.POST.getlist('tags'):
            article.tags.set(tags)
        return redirect('blog:article_detail', article_id=article.id) # 使用命名空间

    # GET 请求：显示表单
    categories = Category.objects.all()
    tags = Tag.objects.all()
    return render(request, 'blog/create_article.html', {'categories': categories, 'tags': tags})

@login_required
def edit_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    if request.user != article.author:
        return redirect('blog:article_list')

    if request.method == 'POST':
        article.title = request.POST['title']
        article.content = request.POST['content']
        article.category_id = request.POST.get('category')
        article.save()
        article.tags.set(request.POST.getlist('tags'))
        return redirect('blog:article_detail', article_id=article.id)

    # GET 请求：显示编辑表单
    categories = Category.objects.all()
    tags = Tag.objects.all()
    return render(request, 'blog/edit_article.html', {'article': article, 'categories': categories, 'tags': tags})

@login_required
def delete_article(request, article_id):
    article = get_object_or_404(Article, id=article_id)
    if request.user == article.author: # 只有作者能删
        article.delete()
    return redirect('blog:article_list') # 无论是否删除，都重定向到列表页