from django.shortcuts import render 
from .models import Review
from django.shortcuts import get_object_or_404


def index(request):
    movies=Review.objects.all()
    return render(request, 'reviews/index.html', {'movies': movies})


def detail(request, slug):
    movie=get_object_or_404(Review, slug=slug)
    return render(request, 'reviews/details.html', {'movie': movie})