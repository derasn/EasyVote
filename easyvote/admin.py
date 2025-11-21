from django.contrib import admin
from .models import Candidate, Position, Ballot

# Register your models here.

class CandidateAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "position")


class BallotAdmin(admin.ModelAdmin):
    list_display = ("voter", "candidate", "time")
    readonly_fields =("voter", "candidate", "time")

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj = None):
        return False

    def has_delete_permission(self, request, obj = None):
        return False

admin.site.register(Candidate, CandidateAdmin)
admin.site.register(Position)
admin.site.register(Ballot, BallotAdmin)