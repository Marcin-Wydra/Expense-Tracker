from django.apps import AppConfig


class CategoriesConfig(AppConfig):
    name = "categories"
    default_auto_field = "django.db.models.BigAutoField"

    def ready(self):
        import categories.signals  # noqa: F401
