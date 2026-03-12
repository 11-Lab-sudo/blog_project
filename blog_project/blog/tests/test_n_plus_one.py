# blog/tests/test_n_plus_one.py
import os
import django

# 设置 Django 环境
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'blog_project.settings')
django.setup()

from django.test import TestCase
from django.db import connection
from ..models import Article, Category, Tag
from ..factories import UserFactory, CategoryFactory, TagFactory, ArticleFactory

# blog/tests/test_n_plus_one.py

class NPlusOneTest(TestCase):
    """测试 N+1 查询问题"""

    def setUp(self):
        """准备测试数据"""
        print("\n🔧 setUp 开始执行...")  # 添加调试输出

        # 创建用户
        self.user = UserFactory(username='testuser')
        print(f"✅ 创建用户: {self.user.username}")

        # 创建分类
        self.category = CategoryFactory(name='测试分类')
        print(f"✅ 创建分类: {self.category.name}")

        # 创建 10 篇文章
        self.articles = []
        for i in range(10):
            article = ArticleFactory(
                author=self.user,
                category=self.category,
                title=f'文章{i}'
            )
            self.articles.append(article)
            print(f"✅ 创建文章 {i+1}/10: {article.title}")

        print(f"🔧 setUp 执行完成，共创建 {len(self.articles)} 篇文章\n")

    def test_optimized_query_count(self):
        """测试优化后的查询次数"""
        print("\n🔍 开始执行测试...")

        # 验证数据是否存在
        article_count = Article.objects.count()
        print(f"📊 数据库中的文章数量: {article_count}")

        # 清空查询日志
        connection.queries_log.clear()

        # 优化查询
        articles = Article.objects.all().select_related(
            'author', 'category'
        ).prefetch_related('tags')

        # 在循环中访问关联字段
        for article in articles:
            author_name = article.author.username
            category_name = article.category.name
            tags = list(article.tags.all())

        total_queries = len(connection.queries)
        print(f"📊 优化后查询次数: {total_queries}")

        # 如果数据为0，测试应该失败并给出明确提示
        if article_count == 0:
            self.fail("❌ 测试数据未创建成功，请检查 setUp 方法")

        self.assertEqual(total_queries, 2)