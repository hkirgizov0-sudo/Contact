from django.contrib import messages
from django.db import models
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.db.models import Model, CharField, EmailField, ForeignKey, CASCADE
from django.conf import settings



# Create your models here.









class Contact(Model):
    full_name = CharField(max_length=255)
    phone = CharField(max_length=20)
    email = EmailField(blank=True, null=True)
    address = CharField(max_length=255)

    owner = ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=CASCADE,
        related_name='contacts'
    )

    def __str__(self):
        return self.full_name