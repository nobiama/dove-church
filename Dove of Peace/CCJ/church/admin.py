from django.contrib import admin

from .models import BibleVerse, ContactMessage, Event, Ministry, Sermon, Service


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("day", "time", "label", "order")
    list_editable = ("order",)
    ordering = ("order",)


@admin.register(Sermon)
class SermonAdmin(admin.ModelAdmin):
    list_display = ("title", "speaker", "scripture", "date", "duration", "order")
    list_editable = ("order",)
    search_fields = ("title", "speaker", "scripture")
    ordering = ("order", "-date")


@admin.register(Ministry)
class MinistryAdmin(admin.ModelAdmin):
    list_display = ("icon", "name", "order")
    list_editable = ("order",)
    ordering = ("order",)


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("date_label", "title", "location", "order")
    list_editable = ("order",)
    ordering = ("order",)


@admin.register(BibleVerse)
class BibleVerseAdmin(admin.ModelAdmin):
    list_display = ("reference", "order")
    list_editable = ("order",)
    ordering = ("order",)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("first_name", "last_name", "email", "created_at", "is_read")
    list_filter = ("is_read", "created_at")
    list_editable = ("is_read",)
    readonly_fields = ("first_name", "last_name", "email", "message", "created_at")
    ordering = ("-created_at",)
