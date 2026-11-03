from django import forms

from rules.models import Rule


class RuleForm(forms.ModelForm):
    keyword = forms.CharField()

    class Meta:
        model = Rule
        fields = ["keyword", "category"]

    def clean_keyword(self) -> list[str]:
        value = self.cleaned_data["keyword"]
        return [kw.strip() for kw in value.split(",") if kw.strip()]
