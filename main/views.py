from django.shortcuts import render
from .models import Banner, Reception_info, Youtube_video, ExpirienceSection, ExpirienceSectionSub, Range_Text, Range_Cards, Kindness_Card

def home_view(request):
    banner = Banner.objects.first()
    reception = Reception_info.objects.first()
    youtube = Youtube_video.objects.first()
    expirience_main = ExpirienceSection.objects.first()
    expirience_cards = ExpirienceSectionSub.objects.all()
    range_text = Range_Text.objects.first()
    range_cards = Range_Cards.objects.all()
    kindness_cards = Kindness_Card.objects.all()
    
    return render(request, "pages/home.html", {
        'Banner': banner,
        'Reception': reception,
        'Youtube': youtube,
        'Expirience_Main': expirience_main,
        'Expirience_Cards': expirience_cards,
        'Range_Text': range_text,
        'Range_Cards': range_cards,
        'Kindness_Cards': kindness_cards,
    })
