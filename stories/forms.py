# DjangoProject\blogProject\blog\forms.py

from django import forms
from .models import StoryPost, StoryComment

class StoryModelForm(forms.ModelForm):
    class Meta:
        model = StoryPost
        fields = ['title', 'content', 'photo']  # 입력받을 필드를 정의

class CommentForm(forms.ModelForm):
    class Meta: 
        model = StoryComment 
        fields = ['comment']