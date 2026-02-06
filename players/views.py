from django.shortcuts import redirect, render

from .forms import PlayerForm
from .models import Player


def index(request):
    if request.method == "POST":
        form = PlayerForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("home")
    else:
        form = PlayerForm()

    players = Player.objects.all().order_by("name")
    return render(request, "players/index.html", {"players": players, "form": form})

