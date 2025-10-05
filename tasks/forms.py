from django import forms
from .models import Tasks
class TaskForms(forms.ModelForm):
    task = forms.CharField(widget=forms.TextInput(attrs={'placeholder':'add task'}))
    class Meta:
        model = Tasks
        fields = '__all__'