from django.db import models

class Todo(models.Model):
    title = models.CharField("タイトル", max_length=200)
    memo = models.TextField("メモ", blank=True)
    due_date = models.DateField("締切日", null=True, blank=True)
    is_done = models.BooleanField("完了", default=False)
    created_at = models.DateTimeField("作成日時", auto_now_add=True)

    def __str__(self):
        return self.title
