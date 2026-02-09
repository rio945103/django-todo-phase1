from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "memo", "due_date"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "例：買い物"}),
            "memo": forms.Textarea(attrs={"class": "form-control", "rows": 3, "placeholder": "メモ（任意）"}),
            "due_date": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }
