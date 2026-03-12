# blog/factories.py
import factory
from django.contrib.auth.models import User
from .models import Category, Tag, Article

class UserFactory(factory.django.DjangoModelFactory):
    """创建测试用户"""
    class Meta:
        model = User
        skip_postgeneration_save = True

    username = factory.Sequence(lambda n: f'user{n}')
    password = factory.PostGenerationMethodCall('set_password', 'testpass123')
    email = factory.LazyAttribute(lambda obj: f'{obj.username}@example.com')

class CategoryFactory(factory.django.DjangoModelFactory):
    """创建测试分类"""
    class Meta:
        model = Category

    name = factory.Sequence(lambda n: f'分类{n}')

class TagFactory(factory.django.DjangoModelFactory):
    """创建测试标签"""
    class Meta:
        model = Tag

    name = factory.Sequence(lambda n: f'标签{n}')

class ArticleFactory(factory.django.DjangoModelFactory):
    """创建测试文章"""
    class Meta:
        model = Article
        skip_postgeneration_save = True

    title = factory.Sequence(lambda n: f'文章标题{n}')
    content = factory.Faker('paragraph', nb_sentences=5)
    author = factory.SubFactory(UserFactory)
    category = factory.SubFactory(CategoryFactory)
    views = 0
    is_published = True

    @factory.post_generation
    def tags(self, create, extracted, **kwargs):
        if not create:
            return
        if extracted:
            for tag in extracted:
                self.tags.add(tag)