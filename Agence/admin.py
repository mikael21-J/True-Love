from django.contrib import admin
from .models import User, Temoignage, SituationMatrimoniale, CentreInteret

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'surnom', 'email', 'age', 'profession', 'situation_matrimoniale')
    search_fields = ('nom', 'prenom', 'email', 'surnom')
    list_filter = ('situation_matrimoniale',)


@admin.register(Temoignage)
class TemoignageAdmin(admin.ModelAdmin):
    list_display = ('nom_user', 'message', 'date_publication')
    search_fields = ('nom_user', 'message')
    list_filter = ('date_publication',)

@admin.register(CentreInteret)
class CentreInteretAdmin(admin.ModelAdmin):
    list_display = ('nom',)
    earch_fields = ('nom',)

@admin.register(SituationMatrimoniale)
class SituationMatrimonialeAdmin(admin.ModelAdmin):
    list_display = ('libelle',)
