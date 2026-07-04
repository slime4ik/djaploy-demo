import socket

from django.conf import settings
from django.db.models import F
from django.shortcuts import render
from django.utils import timezone

from .models import Counter


def index(request):
    Counter.objects.get_or_create(pk=1)
    Counter.objects.filter(pk=1).update(visits=F('visits') + 1)
    counter = Counter.objects.get(pk=1)
    return render(request, 'demo/index.html', {
        'visits': counter.visits,
        'now': timezone.localtime(),
        'debug': settings.DEBUG,
        'host': socket.gethostname(),
    })
