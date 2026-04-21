from goalcontributions.models import GoalContribution
from django import forms


class GoalContributionsForm(forms.ModelForm):
    class Meta:
        model = GoalContribution
        fields = ["amount", "date", "account", "goal"]
