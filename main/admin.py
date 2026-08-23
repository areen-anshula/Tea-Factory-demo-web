from django.contrib import admin
from .models import NavItems, Banner, Reception_info, Youtube_video, ExpirienceSection, ExpirienceSectionSub
from .models import Range_Text, Range_Cards

# Register your models here.
admin.site.register(NavItems)
admin.site.register(Banner)
admin.site.register(Reception_info)
admin.site.register(Youtube_video)
admin.site.register(ExpirienceSection)
admin.site.register(ExpirienceSectionSub)
admin.site.register(Range_Text)
admin.site.register(Range_Cards)
