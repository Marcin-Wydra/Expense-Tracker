from django.test import TestCase
from django.urls import reverse

from accounts.factories import AccountFactory
from users.factories import UserFactory


class AccountViewTest(TestCase):
    def test_redirect_when_not_logged_in(self) -> None:
        url_list = [
            reverse("account"),
            reverse("add_account"),
            reverse("delete_account", kwargs={"pk": 1}),
            reverse("edit_account", kwargs={"pk": 1}),
        ]

        for url in url_list:
            response = self.client.get(url)
            self.assertEqual(response.status_code, 302)
            self.assertIn("login/", response.url)

    def test_user_does_not_see_other_users(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()

        AccountFactory.create_batch(3, user=user1)
        AccountFactory.create_batch(3, user=user2)

        self.client.force_login(user1)
        response = self.client.get(reverse("account"))
        self.assertEqual(list(response.context["accounts"]), list(user1.accounts.all()))

    def test_edit_different_user_shows_404(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()
        account = AccountFactory.create(user=user2)

        self.client.force_login(user1)
        response = self.client.get(reverse("edit_account", kwargs={"pk": account.pk}))
        self.assertEqual(response.status_code, 404)

    def test_delete_different_user_shows_404(self) -> None:
        user1 = UserFactory.create()
        user2 = UserFactory.create()

        account = AccountFactory.create(user=user2)
        self.client.force_login(user1)

        response = self.client.get(reverse("delete_account", kwargs={"pk": account.pk}))
        self.assertEqual(response.status_code, 404)
