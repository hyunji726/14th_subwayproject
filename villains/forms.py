# DjangoProject\blogProject\blog\forms.py

from django import forms
from .models import VillainPost, VillainComment

class VillainModelForm(forms.ModelForm):
    class Meta:
        model = VillainPost
        fields = ['line', 'title', 'content', 'photo']  # 입력받을 필드를 정의

class CommentForm(forms.ModelForm):
    class Meta: 
        model = VillainComment
        fields = ['comment']