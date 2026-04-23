from goals.views import CreateGoalView
from django.urls import path

urlpatterns = [
    path("add/", CreateGoalView.as_view(), name="add_goal"),
]
