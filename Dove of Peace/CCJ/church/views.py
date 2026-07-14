from django.contrib import messages
from django.shortcuts import redirect, render

from .models import BibleVerse, Event, Ministry, Sermon, Service


def index(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        email = request.POST.get("email", "").strip()
        message_text = request.POST.get("message", "").strip()

        if first_name and email and message_text:
            from .models import ContactMessage

            ContactMessage.objects.create(
                first_name=first_name,
                last_name=last_name,
                email=email,
                message=message_text,
            )
            messages.success(
                request, "Thanks for reaching out — we'll be in touch soon!"
            )
        else:
            messages.error(request, "Please fill in your name, email and message.")
        return redirect("church:index")

    sermons = list(Sermon.objects.all())
    verses = list(BibleVerse.objects.all())

    context = {
        "nav_links": ["Home", "About", "Sermons", "Events", "Ministries", "Give"],
        "services": Service.objects.all(),
        "sermons": sermons,
        "ministries": Ministry.objects.all(),
        "events": Event.objects.all(),
        "verses": verses,
        "verses_json": [
            {"text": v.text, "ref": v.reference} for v in verses
        ],
        "sermons_json": [
            {
                "title": s.title,
                "scripture": s.scripture,
                "speaker": s.speaker,
                "date": s.date.strftime("%B %-d, %Y") if s.date else "",
                "duration": s.duration,
                "img": s.image_url,
            }
            for s in sermons
        ],
        "contact_services": Service.objects.all(),
    }
    return render(request, "church/index.html", context)

def about(request):
    return render(request, "church/about.html", {
        "services": Service.objects.all(),
        "ministries": Ministry.objects.all(),
        "events": Event.objects.all(),
    })


def ministries(request):
    return render(request, "church/ministries.html", {
        "ministries": Ministry.objects.all(),
    })


def events(request):
    return render(request, "church/events.html", {
        "events": Event.objects.all(),
    })

def gallery(request):
    return render(request, "church/gallery.html", {
        "ministries": Ministry.objects.all(),
        "events": Event.objects.all(),
    })

def contact(request):
    return render(request, "church/contact.html", {
        "services": Service.objects.all(),
    })