# website/admin.py

from django.contrib import admin
from .models import FAQCategory, FAQItem, VisitBooking


class FAQItemInline(admin.StackedInline):
    model = FAQItem
    extra = 1
    fields = ('question', 'answer', 'order', 'is_active')


@admin.register(FAQCategory)
class FAQCategoryAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active', 'item_count')
    list_editable = ('order', 'is_active')
    search_fields = ('title',)
    inlines = [FAQItemInline]

    def item_count(self, obj):
        return obj.items.count()
    item_count.short_description = 'Questions'


@admin.register(FAQItem)
class FAQItemAdmin(admin.ModelAdmin):
    list_display = ('question', 'category', 'order', 'is_active')
    list_filter = ('category', 'is_active')
    list_editable = ('order', 'is_active')
    search_fields = ('question', 'answer')


@admin.register(VisitBooking)
class VisitBookingAdmin(admin.ModelAdmin):
    list_display = (
        'full_name',
        'mobile_number',
        'garment',
        'preferred_date',
        'preferred_time',
        'area_pincode',
        'status',
        'created_at',
    )
    list_filter = ('status', 'garment', 'preferred_time', 'preferred_date')
    list_editable = ('status',)
    search_fields = ('full_name', 'mobile_number', 'area_pincode', 'notes')
    readonly_fields = ('created_at',)