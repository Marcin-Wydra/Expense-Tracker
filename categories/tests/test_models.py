from django.contrib.auth.models import User
from django.test import TestCase

from categories.factories import CategoryFactory
from categories.models import Category
from users.factories import UserFactory


class TestCategoriesModel(TestCase):
    def test_user_cascade_delete(self):
        user = UserFactory.create()
        CategoryFactory.create(user=user)

        user.delete()

        self.assertEqual(Category.objects.count(), 0)

    def test_str_returns_name(self):
        category = CategoryFactory.create(name='food')

        self.assertEqual(str(category), 'food')

    def test_category_type_choices(self):
        category1 = CategoryFactory.create(type='INCOME')
        category2 = CategoryFactory.create(type='EXPENSE')

        category1.full_clean()
        category2.full_clean()

    def test_user_nullable(self):
        category = CategoryFactory.create(user=None)
        category.full_clean()

    def test_keyword_default_empty_list(self):
        category = CategoryFactory.create(keyword=[])
        self.assertEqual(category.keyword, [])

    def test_keyword_stores_list_of_strings(self):
        category = CategoryFactory.create(keyword=['transfer', 'payment'])
        category.refresh_from_db()
        self.assertEqual(category.keyword, ['transfer', 'payment'])





