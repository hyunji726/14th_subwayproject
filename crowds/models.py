from django.db import models
from django.contrib.auth.models import User # 우리가 사용하는 장고 내장 모델

class CrowdPost(models.Model):
    LINE_CHOICES = {
        ('1', '1호선'),
        ('2', '2호선'),
        ('3', '3호선'),
        ('4', '4호선'),
        ('5', '5호선'),
        ('6', '6호선'),
        ('7', '7호선'),
        ('8', '8호선'),
        ('9', '9호선'),
    }
    CROWD_CHOICES = {
        ('low', '여유'),
        ('normal', '보통'),
        ('high', '혼잡'),
        ('hell', '매우 혼잡'),
    }
    line = models.CharField("호선", max_length=2, choices=LINE_CHOICES)
    direction = models.TextField("방향", max_length=50)
    time = models.CharField("시간대", max_length=30)
    crowd_level = models.CharField("혼잡도", max_length=10, choices=CROWD_CHOICES)
    content = models.TextField("내용")
    created_at = models.DateTimeField("작성일", auto_now_add=True)

    photo = models.ImageField(verbose_name="이미지", 
								blank=True, null=True, upload_to='crowd_photo')
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)

    def __str__(self):  #admin에서 글 제목을 표시
        return f"{self.get_line_display()} {self.time}"
    
class CrowdComment(models.Model):
    comment = models.CharField(max_length=200)
    date = models.DateTimeField(auto_now_add=True)
    article = models.ForeignKey(CrowdPost, on_delete=models.CASCADE,
															    related_name='comments')
    author = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    def __str__(self): 
        return self.comment
