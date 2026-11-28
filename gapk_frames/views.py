from django.shortcuts import render


def about(request):
    return render(request, 'gapk_frames/about.html')

def story(request):
    return render(request, 'gapk_frames/story.html')

def vision(request):
    return render(request, 'gapk_frames/vision.html')

def awards(request):
    return render(request, 'gapk_frames/awards.html')

def film(request):
    return render(request, 'gapk_frames/film.html')