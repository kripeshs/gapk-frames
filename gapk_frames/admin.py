from django.contrib import admin
from .models import (
    AboutPage,
    AwardsPage,
    ComicItem,
    ComicPage,
    FilmPage,
    ShortVideo,
    StoryPage,
    VisionPage,
)


@admin.register(AboutPage)
class AboutPageAdmin(admin.ModelAdmin):
    list_display = ("__str__", "hero_heading")

@admin.register(StoryPage)
class StoryPageAdmin(admin.ModelAdmin):
    list_display = ("__str__", "title")

@admin.register(VisionPage)
class VisionPageAdmin(admin.ModelAdmin):
    list_display = ("__str__", "title")

@admin.register(AwardsPage)
class AwardsPageAdmin(admin.ModelAdmin):
    list_display = ("__str__", "title")

class ComicPageInline(admin.TabularInline):
    model = ComicPage
    extra = 3
    fields = ("page_number", "caption", "page_image")


@admin.register(ComicItem)
class ComicItemAdmin(admin.ModelAdmin):
    list_display = ("title", "category_label", "is_published")
    prepopulated_fields = {"slug": ("title",)}
    inlines = [ComicPageInline]


@admin.register(FilmPage)
class FilmPageAdmin(admin.ModelAdmin):
    pass


@admin.register(ShortVideo)
class ShortVideoAdmin(admin.ModelAdmin):
    list_display = ("title", "category_label", "is_published")
    prepopulated_fields = {"slug": ("title",)}