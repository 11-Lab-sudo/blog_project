from django.db import models
from django.contrib.auth.models import User  # 导入Django自带用户模型


# ==========================
# 1️⃣ 分类表
# ==========================
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    # 分类名称
    # max_length=100 表示最多100个字符
    # unique=True 表示不能重复

    create_time = models.DateTimeField(auto_now_add=True)
    # 创建时间
    # auto_now_add=True 表示创建时自动记录时间

    def __str__(self):
        return self.name
        # 在后台显示分类名称


# ==========================
# 2️⃣ 标签表
# ==========================
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True)
    # 标签名称

    def __str__(self):
        return self.name


# ==========================
# 3️⃣ 文章表（核心）
# ==========================
class Article(models.Model):
    # ===== 基本信息 =====
    title = models.CharField(max_length=200)
    # 文章标题
    content = models.TextField()
    # 文章正文（文本类型，没有长度限制）
    cover = models.ImageField(upload_to='covers/', null=True, blank=True)
    # ===== 作者 =====
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    # 外键关联 Django 自带的用户表
    # on_delete=models.CASCADE 表示用户删除时文章也删除
    # ===== 分类 =====
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True
    )
    # 外键关联分类
    # SET_NULL 表示分类删除后文章不删，只是分类变空
    # null=True 表示数据库允许为空

    # ===== 标签（多对多关系）=====
    tags = models.ManyToManyField(Tag)
    # 一篇文章可以有多个标签
    # 一个标签可以属于多个文章

    # ===== 统计字段 =====
    views = models.PositiveIntegerField(default=0)
    # 浏览量
    # default=0 表示默认0

    # ===== 时间字段 =====
    create_time = models.DateTimeField(auto_now_add=True)
    # 创建时间

    update_time = models.DateTimeField(auto_now=True)
    # 更新时间（每次修改自动更新）

    # ===== 是否发布 =====
    is_published = models.BooleanField(default=True)
    # 是否发布（可以做草稿功能）

    def __str__(self):
        return self.title