from django.contrib import admin
from .models import NavItems, Banner, Reception_info, Youtube_video, ExpirienceSection, ExpirienceSectionSub

# Register your models here.
admin.site.register(NavItems)
admin.site.register(Banner)
admin.site.register(Reception_info)
admin.site.register(Youtube_video)
admin.site.register(ExpirienceSection)
admin.site.register(ExpirienceSectionSub)
