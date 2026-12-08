from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from gapk_frames import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.about, name="home"),
    path("about/", views.about, name="about"),
    path("story/", views.story, name="story"),
    path("vision/", views.vision, name="vision"),
    path("awards/", views.awards, name="awards"),
    path("film/", views.film, name="film"),
    path("comics/<slug:slug>/", views.comic_detail, name="comic_detail"),
    path("videos/<slug:slug>/", views.short_video_detail, name="short_video_detail"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)