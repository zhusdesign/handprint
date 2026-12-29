from django.db import models

# Create your models here.
class User(models.Model):
    username = models.CharField(max_length=20)
    password = models.CharField(max_length=20)
    class Meta:
        db_table = "User"
class Info(models.Model):
    dayTime = models.DateTimeField()
    x=models.FloatField()
    y=models.FloatField()
    z=models.FloatField()
    class Meta:
        db_table = "Info"

    def __str__(self):
        return self.dayTime.strftime('%Y-%m-%d %H:%M:%S')


class ShareLink(models.Model):
    share_link = models.CharField(max_length=50, unique=True)  # 分享链接，保证唯一性
    file_path = models.CharField(max_length=200)  # Excel 文件的路径
    created_at = models.DateTimeField(auto_now_add=True)  # 创建时间

    def __str__(self):
        return self.share_link

