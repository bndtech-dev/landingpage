from django.shortcuts import render

from website.models import (
    FAQ,
    Feature,
    HeroStat,
    MetaPixel,
    SiteSetting,
    SolutionItem,
    Testimonial,
    TrustBadge,
)


def home(request):
    site = SiteSetting.objects.filter(is_active=True).order_by('-updated_at').first()
    context = {
        'site': site,
        'hero_stats': HeroStat.objects.filter(is_active=True),
        'trust_badges': TrustBadge.objects.filter(is_active=True),
        'features': Feature.objects.filter(is_active=True),
        'solution_items': SolutionItem.objects.filter(is_active=True),
        'testimonials': Testimonial.objects.filter(is_active=True),
        'faqs': FAQ.objects.filter(is_active=True),
        'meta_pixels': MetaPixel.objects.filter(is_active=True),
    }
    return render(request, 'landing/home.html', context)
