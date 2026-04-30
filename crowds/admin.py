from django.contrib import admin
from .models import CrowdPost, CrowdComment

admin.site.register(CrowdPost)
admin.site.register(CrowdComment)
# Register your models here.
