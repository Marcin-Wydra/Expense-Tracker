from django import forms

from rules.models import Rule


class RuleForm(forms.ModelForm):
    class Meta:
        model = Rule
        fields = ["keyword", "category"]
