from django.shortcuts import get_object_or_404, render
from .models import (
    AboutPage,
    AwardsPage,
    ComicItem,
    FilmPage,
    ShortVideo,
    StoryPage,
    VisionPage,
)


def about(request):
    about_page = AboutPage.objects.first()
    return render(request, "gapk_frames/about.html", {
        "about_page": about_page,
    })


def story(request):
    story_page = StoryPage.objects.first()
    return render(request, "gapk_frames/story.html", {
        "story_page": story_page,
    })


def vision(request):
    vision_page = VisionPage.objects.first()
    return render(request, "gapk_frames/vision.html", {
        "vision_page": vision_page,
    })


def awards(request):
    awards_page = AwardsPage.objects.first()
    return render(request, "gapk_frames/awards.html", {
        "awards_page": awards_page,
    })


def film(request):
    film_page = FilmPage.objects.first()
    comic_items = ComicItem.objects.filter(is_published=True)
    short_videos = ShortVideo.objects.filter(is_published=True)
    return render(request, "gapk_frames/film.html", {
        "film_page": film_page,
        "comic_items": comic_items,
        "short_videos": short_videos,
    })


def comic_detail(request, slug):
    comic = get_object_or_404(ComicItem, slug=slug, is_published=True)
    return render(request, "gapk_frames/comic_detail.html", {
        "comic": comic,
    })


def short_video_detail(request, slug):
    video = get_object_or_404(ShortVideo, slug=slug, is_published=True)
    return render(request, "gapk_frames/short_video_detail.html", {
        "video": video,
    })