from django.test import TestCase
from ..factories import UserFactory
from django.contrib.auth import get_user_model

User = get_user_model()


class UserFactoryTest(TestCase):
    def test_create_user_using_factory(self) -> None:
        user = UserFactory.create()

        self.assertIsInstance(user, User)
        self.assertEqual(User.objects.count(), 1)

    def test_create_users_batch_using_factory(self) -> None:
        users = UserFactory.create_batch(10)

        self.assertEqual(len(users), 10)
        self.assertEqual(User.objects.count(), 10)

    def test_password_is_set_correctly(self) -> None:
        user = UserFactory.create()

        self.assertTrue(user.check_password("password123"))

    def test_email_derived_from_username(self) -> None:
        user = UserFactory.create()

        self.assertEqual(user.email, f"{user.username}@example.com")

    def test_usernames_are_unique_in_batch(self) -> None:
        users = UserFactory.create_batch(5)
        usernames = [u.username for u in users]

        self.assertEqual(len(usernames), len(set(usernames)))

    def test_password_is_hashed(self) -> None:
        user = UserFactory.create()

        self.assertNotEqual(user.password, "password123")
        self.assertTrue(user.password.startswith("pbkdf2"))
