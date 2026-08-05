from django.db import models


class Counter(models.Model):
    """Homepage visit counter — proves that migrations and the DB work."""

    visits = models.PositiveIntegerField('visits', default=0)

    class Meta:
        verbose_name = 'counter'
        verbose_name_plural = 'counters'

    def __str__(self):
        return f'visits: {self.visits}'
