# DjangoProject\blogProject\blog\forms.py

from django import forms
from .models import CrowdPost, CrowdComment

class CrowdModelForm(forms.ModelForm):
    class Meta:
        model = CrowdPost
        fields = ['line', 'direction', 'time', 'crowd_level', 'content', 'photo']  # 입력받을 필드를 정의
class CommentForm(forms.ModelForm):
    class Meta: 
        model = CrowdComment
        fields = ['comment']