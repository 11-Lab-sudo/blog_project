# blog_project/blog/tests/test_permissions.py
import os
import django
import sys

# 设置 Django 环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

# 现在导入 Django 模块
from django.test import TestCase
from django.contrib.auth.models import User
from django.shortcuts import reverse
from ..models import Article
from ..factories import UserFactory, CategoryFactory, TagFactory, ArticleFactory

class PermissionTests(TestCase):
    """权限测试 - 对应简历上的'发现2处越权访问漏洞'"""

    def setUp(self):
        """每个测试前准备数据"""
        # 创建两个普通用户
        self.user1 = UserFactory(username='user1')
        self.user2 = UserFactory(username='user2')

        # 创建管理员
        self.admin = User.objects.create_superuser(
            username='admin',
            password='admin123',
            email='admin@test.com'
        )

        # 创建分类和标签
        self.category = CategoryFactory(name='测试分类')
        self.tag = TagFactory(name='测试标签')

        # user1 创建一篇文章
        self.article = ArticleFactory(
            author=self.user1,
            category=self.category,
            title='测试文章'
        )
        self.article.tags.add(self.tag)

    def test_unauthenticated_cannot_create_article(self):
        """测试1：未登录用户不能创建文章"""
        response = self.client.get('/create/')
        self.assertEqual(response.status_code, 302)  # 重定向到登录页
        print("✅ 未登录用户不能创建文章")

    def test_authenticated_user_can_create_article(self):
        """测试2：登录用户可以创建文章"""
        self.client.login(username='user1', password='testpass123')
        response = self.client.get('/create/')
        self.assertEqual(response.status_code, 200)
        print("✅ 登录用户可以创建文章")

    def test_user_cannot_edit_others_article(self):
        """测试3：用户不能修改别人的文章（越权漏洞1）"""
        self.client.login(username='user2', password='testpass123')
        response = self.client.get(f'/article/{self.article.id}/edit/')
        # 应该重定向（没权限）
        self.assertEqual(response.status_code, 302)
        print("✅ 用户不能修改别人的文章 - 越权漏洞已修复")

    def test_author_can_edit_own_article(self):
        """测试4：作者可以修改自己的文章"""
        self.client.login(username='user1', password='testpass123')
        response = self.client.get(f'/article/{self.article.id}/edit/')
        self.assertEqual(response.status_code, 200)
        print("✅ 作者可以修改自己的文章")

    def test_user_cannot_delete_others_article(self):
        """测试5：用户不能删除别人的文章（越权漏洞2）"""
        self.client.login(username='user2', password='testpass123')
        response = self.client.post(f'/article/{self.article.id}/delete/')
        # 应该重定向（没权限）
        self.assertEqual(response.status_code, 302)

        # 验证文章还在
        article = Article.objects.filter(id=self.article.id).first()
        self.assertIsNotNone(article)
        print("✅ 用户不能删除别人的文章 - 越权漏洞已修复")

    def test_author_can_delete_own_article(self):
        """测试6：作者可以删除自己的文章"""
        self.client.login(username='user1', password='testpass123')
        response = self.client.post(f'/article/{self.article.id}/delete/')
        self.assertEqual(response.status_code, 302)

        # 验证文章已删除
        article = Article.objects.filter(id=self.article.id).first()
        self.assertIsNone(article)
        print("✅ 作者可以删除自己的文章")