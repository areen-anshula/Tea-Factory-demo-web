from django.shortcuts import render
from .models import Banner, Reception_info, Youtube_video

def home_view(request):
    banner = Banner.objects.first()
    reception = Reception_info.objects.first()
    youtube = Youtube_video.objects.first()
    return render(request, "pages/home.html", {
        'Banner': banner,
        'Reception': reception,
        'Youtube': youtube
    })

