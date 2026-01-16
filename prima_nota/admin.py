from django.contrib import admin
from .models import Conto, ScritturaContabile, RigaScrittura

admin.site.register(Conto)
admin.site.register(ScritturaContabile)
admin.site.register(RigaScrittura)
