from django.db import models


class Counter(models.Model):
    """Счётчик посещений главной — доказывает, что миграции и БД работают."""

    visits = models.PositiveIntegerField('посещений', default=0)

    class Meta:
        verbose_name = 'счётчик'
        verbose_name_plural = 'счётчики'

    def __str__(self):
        return f'посещений: {self.visits}'
