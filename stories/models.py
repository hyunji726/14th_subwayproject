from django.db import models
from django.contrib.auth.models import User # 우리가 사용하는 장고 내장 모델

class StoryPost(models.Model):
    title = models.CharField("제목", max_length=100)
    content = models.TextField("내용")
    created_at = models.DateTimeField("작성일", auto_now_add=True)

    photo = models.ImageField(verbose_name="이미지", 
								blank=True, null=True, upload_to='story_photo')
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.title
    
class StoryComment(models.Model):
    comment = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now_add=True)
    article = models.ForeignKey(StoryPost, on_delete=models.CASCADE,
															    related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    def __str__(self): 
        return self.comment
