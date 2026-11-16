from django.test import TestCase

from categories.factories import CategoryFactory
from rules.forms import RuleForm


class TestRuleForm(TestCase):
    def test_form_valid_data(self) -> None:
        category = CategoryFactory.create()

        form = RuleForm(data={"keyword": "food, groceries", "category": category.pk})

        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["keyword"], ["food", "groceries"])

    def test_clean_keyword_splits_and_strips_comma_separated_values(self) -> None:
        category = CategoryFactory.create()

        form = RuleForm(
            data={"keyword": " food , groceries ,drink", "category": category.pk}
        )

        self.assertTrue(form.is_valid())
        self.assertEqual(form.cleaned_data["keyword"], ["food", "groceries", "drink"])

    def test_clean_keyword_only_commas_is_invalid(self) -> None:
        category = CategoryFactory.create()

        form = RuleForm(data={"keyword": " , ,", "category": category.pk})

        self.assertFalse(form.is_valid())
        self.assertIn("keyword", form.errors)

    def test_form_missing_keyword_invalid(self) -> None:
        category = CategoryFactory.create()

        form = RuleForm(data={"keyword": "", "category": category.pk})

        self.assertFalse(form.is_valid())

    def test_form_missing_category_invalid(self) -> None:
        form = RuleForm(data={"keyword": "food"})

        self.assertFalse(form.is_valid())
