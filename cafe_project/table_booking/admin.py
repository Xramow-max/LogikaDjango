from django.contrib import admin
from .models import Client, Table, Booking

# Register your models here.

admin.site.register(Client)
admin.site.register(Table)
admin.site.register(Booking)
