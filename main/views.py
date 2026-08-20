from django.shortcuts import render
from .models import Banner, Reception_info, Youtube_video, ExpirienceSection, ExpirienceSectionSub

def home_view(request):
    banner = Banner.objects.first()
    reception = Reception_info.objects.first()
    youtube = Youtube_video.objects.first()
    expirience_main = ExpirienceSection.objects.first()
    expirience_cards = ExpirienceSectionSub.objects.all()
    
    return render(request, "pages/home.html", {
        'Banner': banner,
        'Reception': reception,
        'Youtube': youtube,
        'Expirience_Main': expirience_main,
        'Expirience_Cards': expirience_cards
    })

