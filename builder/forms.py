from django import forms
from .catalog import CATALOG, CATEGORIES


class BuildForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for key, label in CATEGORIES:
            self.fields[key] = forms.ChoiceField(
                label=label,
                choices=[(item["id"], f'{item["name"]} - ${item["price"]}') for item in CATALOG[key]],
                widget=forms.Select(attrs={"class": "component-select"}),
            )
