from rules.views import CreateRule
from django.urls import path

urlpatterns = [
    path("add/", CreateRule.as_view(), name="add_rule"),
]
