from django import template
from django.conf import settings
from main.models import NavItems

register = template.Library()

@register.inclusion_tag('components/navbar.html')
def render_navbar():
    items = NavItems.objects.filter(parent=None).prefetch_related('children').order_by('order')
    return {
        'nav_items': items,
        'MEDIA_URL': settings.MEDIA_URL,
    }
