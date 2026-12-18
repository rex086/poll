from django.db import models
#資料模型放這裡 定義每一種資料長什麼樣子
# Create your models here.
class Poll(models.Model):
    subject = models.CharField("投票主題", max_length = 64)#檔案類型為文字
    created = models.DateTimeField("建立時間", auto_now_add = True)#檔案類行為時間和日期
    desc = models.TextField("投票說明",)#可能會有很多行文字用這個
    def __str__(self):
        return "{}){}".format(self.id, self.subject)

class Option(models.Model):
    title = models.CharField("選項文字", max_length=64)
    votes = models.IntegerField("票數", default = 0 )
    poll_id = models.IntegerField("所屬投票主題")
    def _str_(self):
        return f"[{self.poll_id}]{self.title}"
