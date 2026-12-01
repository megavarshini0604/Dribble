from django.conf import settings
from django.db.models import Q
from django.shortcuts import render

from .models import Shot


SAMPLE_SHOTS = [
    {
        "title": "A little more sunshine",
        "designer": "Maya Chen",
        "category": "Illustration",
        "image_url": "https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?auto=format&fit=crop&w=900&q=85",
        "likes": 248,
    },
    {
        "title": "Make room to grow",
        "designer": "Studio North",
        "category": "Branding",
        "image_url": "https://images.unsplash.com/photo-1494438639946-1ebd1d20bf85?auto=format&fit=crop&w=900&q=85",
        "likes": 193,
    },
    {
        "title": "Soft shapes, loud ideas",
        "designer": "Noah Williams",
        "category": "Typography",
        "image_url": "https://images.unsplash.com/photo-1558655146-d09347e92766?auto=format&fit=crop&w=900&q=85",
        "likes": 327,
    },
    {
        "title": "A slower kind of Sunday",
        "designer": "Amara Okafor",
        "category": "Product design",
        "image_url": "https://images.unsplash.com/photo-1490750967868-88aa4486c946?auto=format&fit=crop&w=900&q=85",
        "likes": 156,
    },
]


def home(request):
    query = request.GET.get("q", "").strip()
    shots = Shot.objects.all()

    if query:
        shots = shots.filter(
            Q(title__icontains=query)
            | Q(designer__icontains=query)
            | Q(category__icontains=query)
        )

    if not Shot.objects.exists():
        shots = [
            shot for shot in SAMPLE_SHOTS
            if not query or query.casefold() in
            f"{shot['title']} {shot['designer']} {shot['category']}".casefold()
        ]

    return render(request, "gallery/home.html", {
        "shots": shots[:8],
        "search_query": query,
        "student_name": settings.STUDENT_NAME,
        "register_number": settings.REGISTER_NUMBER,
    })