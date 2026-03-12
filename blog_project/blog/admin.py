from django.contrib import admin
from .models import Category, Tag, Article


# ==========================
# 1️⃣ 分类后台显示配置
# ==========================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'create_time')
    # 后台列表显示哪些字段

    search_fields = ('name',)
    # 后台搜索框（可以搜索分类名）

    list_filter = ('create_time',)
    # 右侧过滤栏


# ==========================
# 2️⃣ 标签后台配置
# ==========================
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


# ==========================
# 3️⃣ 文章后台配置（核心）
# ==========================
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'author',
        'category',
        'views',
        'is_published',
        'create_time'
    )
    # 后台列表展示字段

    list_filter = (
        'is_published',
        'create_time',
        'category'
    )
    # 过滤功能

    search_fields = (
        'title',
        'content'
    )
    # 搜索文章标题和内容

    list_editable = ('is_published',)
    # 可以在列表页直接修改是否发布

    filter_horizontal = ('tags',)
    # 多对多字段用横向选择器（好看又好用）