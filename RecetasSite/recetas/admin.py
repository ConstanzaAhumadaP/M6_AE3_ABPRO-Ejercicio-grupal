from django.contrib import admin
from .models import Receta

admin.site.register(Receta)
class RecetaAdmin(admin.ModelAdmin):
    list_display = ('nombre',)

