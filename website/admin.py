from django.contrib import admin

from .models import (
    ContactMessage,
    FAQ,
    Feature,
    HeroStat,
    MetaPixel,
    SiteSetting,
    SolutionItem,
    Testimonial,
    TrustBadge,
)


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = ('site_name', 'email', 'phone', 'is_active', 'updated_at')
    list_filter = ('is_active',)
    search_fields = ('site_name', 'brand_short_name', 'tagline', 'email')
    fieldsets = (
        ('Brand & SEO', {
            'fields': (
                'site_name',
                'brand_short_name',
                'logo',
                'tagline',
                'description',
                'meta_title',
                'meta_description',
                'meta_keywords',
                'og_title',
                'og_description',
                'is_active',
            )
        }),
        ('Hero', {
            'fields': (
                'hero_eyebrow',
                'hero_title',
                'hero_description',
                'primary_button_text',
                'primary_button_url',
                'secondary_button_text',
                'secondary_button_url',
                'dashboard_percentage',
            )
        }),
        ('Section Headings', {
            'fields': (
                'feature_eyebrow',
                'feature_title',
                'solution_eyebrow',
                'solution_title',
                'solution_description',
                'testimonial_eyebrow',
                'testimonial_title',
                'faq_eyebrow',
                'faq_title',
                'cta_eyebrow',
                'cta_title',
                'cta_button_text',
            )
        }),
        ('Contact', {
            'fields': ('email', 'phone', 'address')
        }),
    )


@admin.register(HeroStat)
class HeroStatAdmin(admin.ModelAdmin):
    list_display = ('value', 'label', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('value', 'label')


@admin.register(TrustBadge)
class TrustBadgeAdmin(admin.ModelAdmin):
    list_display = ('label', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('label',)


@admin.register(Feature)
class FeatureAdmin(admin.ModelAdmin):
    list_display = ('title', 'icon_label', 'order', 'is_active', 'updated_at')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')


@admin.register(SolutionItem)
class SolutionItemAdmin(admin.ModelAdmin):
    list_display = ('description', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('description',)


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('name', 'role', 'company', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'company')
    search_fields = ('name', 'role', 'company', 'quote')


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active', 'updated_at')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('question', 'answer')


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'created_at')
    list_editable = ('is_read',)
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(MetaPixel)
class MetaPixelAdmin(admin.ModelAdmin):
    list_display = ('name', 'pixel_id', 'is_active', 'updated_at')
    list_editable = ('is_active',)
    list_filter = ('is_active',)
    search_fields = ('name', 'pixel_id')
    fields = ('name', 'pixel_id', 'is_active')
