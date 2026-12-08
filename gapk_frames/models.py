from django.db import models
from django.utils.text import slugify


class FilmPage(models.Model):
    teaser_title = models.CharField(
        max_length=200,
        default="THE LOST SUPERHERO WILL SAVE THE CITY",
    )
    teaser_subtitle = models.CharField(
        max_length=200,
        default="Teaser trailer coming soon",
    )
    teaser_video = models.FileField(
        upload_to="film/teasers/",
        blank=True,
        null=True,
    )
    teaser_poster = models.ImageField(
        upload_to="film/posters/",
        blank=True,
        null=True,
    )
    hero_heading_prefix = models.CharField(max_length=50, default="GAPK")
    hero_heading_rest = models.CharField(max_length=50, default="Frames")
    hero_subtitle = models.CharField(
        max_length=255,
        default="From Comic Page to Screen — A Live-Action Proof of Concept Short Film",
    )
    explore_button_text = models.CharField(max_length=80, default="Explore the Film")
    explore_button_url = models.URLField(
        default="https://www.youtube.com/watch?v=YOUR_VIDEO_ID"
    )
    premise_heading = models.CharField(max_length=100, default="The Premise")
    premise_paragraph_1 = models.TextField(
        default=(
            "GAPK Frames Film adapts original comic concepts into live-action "
            "storytelling and proof-of-concept cinema. Developed to bridge comic "
            "panel pacing with screen direction, visual motifs, and character-driven "
            "drama, each concept shows how our stories translate into motion."
        )
    )
    premise_paragraph_2 = models.TextField(
        blank=True,
        default=(
            "Built for audiences and creative collaborators, this screen vision "
            "highlights how our original comic worlds scale from sequential art "
            "into short-form film and episodic storytelling."
        ),
    )

    class Meta:
        verbose_name = "Film Page Settings"
        verbose_name_plural = "Film Page Settings"

    def __str__(self):
        return "Film Page Settings"


class ComicItem(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category_label = models.CharField(max_length=50, default="GAPK")
    description = models.CharField(max_length=300, blank=True)
    full_story = models.TextField(blank=True)
    image = models.ImageField(upload_to="comics/covers/", blank=True, null=True)
    character_image = models.ImageField(
        upload_to="comics/characters/", blank=True, null=True
    )
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        ordering = ["id"]

    def save(self, *args, **kwargs):
        if not self.slug and self.title:
            base_slug = slugify(self.title) or "comic"
            slug = base_slug
            counter = 1
            while ComicItem.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class ComicPage(models.Model):
    comic = models.ForeignKey(
        ComicItem,
        on_delete=models.CASCADE,
        related_name="pages",
    )
    page_number = models.PositiveIntegerField(default=1)
    caption = models.CharField(max_length=200, blank=True)
    page_image = models.ImageField(upload_to="comics/pages/")

    class Meta:
        ordering = ["page_number", "id"]

    def __str__(self):
        label = self.caption or f"Page {self.page_number}"
        return f"{self.comic.title} - {label}"


class ShortVideo(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    category_label = models.CharField(max_length=50, default="SHORT FILM")
    description = models.CharField(max_length=300, blank=True)
    synopsis = models.TextField(blank=True)
    video_file = models.FileField(
        upload_to="film/short_videos/",
        blank=True,
        null=True,
        help_text="Upload an MP4/WebM short video file.",
    )
    video_url = models.URLField(
        blank=True,
        help_text="Optional external video URL (used if no video file is uploaded).",
    )
    poster_image = models.ImageField(
        upload_to="film/short_posters/",
        blank=True,
        null=True,
        help_text="Optional thumbnail/poster image before playing.",
    )
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)

    class Meta:
        ordering = ["id"]

    def save(self, *args, **kwargs):
        if not self.slug and self.title:
            base_slug = slugify(self.title) or "short-video"
            slug = base_slug
            counter = 1
            while ShortVideo.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class AboutPage(models.Model):
    hero_badge = models.CharField(max_length=80, default="ORIGIN STORY")
    hero_heading = models.CharField(
        max_length=200, default="About GAPK FRAMES"
    )
    hero_subtitle = models.CharField(
        max_length=255,
        default="A comic ready to become something bigger.",
    )
    hero_note = models.CharField(
        max_length=255,
        default="Started in 2020 with big panels & bigger dreams!",
    )
    hero_image = models.ImageField(
        upload_to="about/hero/",
        blank=True,
        null=True,
        help_text="Optional hero background image (defaults to static Image.jpeg).",
    )
    story_image = models.ImageField(
        upload_to="about/cards/",
        blank=True,
        null=True,
        help_text="Optional picture shown on the right side of the Who Are We card.",
    )
    vision_image = models.ImageField(
        upload_to="about/cards/",
        blank=True,
        null=True,
        help_text="Optional picture shown on the right side of the Our Vision card.",
    )
    awards_image = models.ImageField(
        upload_to="about/cards/",
        blank=True,
        null=True,
        help_text="Optional picture shown on the right side of the Awards card.",
    )

    story_badge = models.CharField(max_length=80, default="CHAPTER 01")
    story_heading = models.CharField(max_length=200, default="Who are we")
    story_paragraph = models.TextField(
        default=(
            "GAPK Comics is an independent comic company founded in 2020 by "
            "four friends: Ganesh, Ahmed, Pratham and Kripesh. Our journey "
            "began during the COVID-19 pandemic, when our shared passion for "
            "comics, storytelling and creativity inspired us to turn our ideas "
            "into something special."
        )
    )
    story_note = models.CharField(
        max_length=255,
        default="Four creators, one shared universe.",
    )
    story_button_text = models.CharField(max_length=80, default="Read More")

    vision_badge = models.CharField(max_length=80, default="CHAPTER 02")
    vision_heading = models.CharField(
        max_length=200, default="Our Vision & The Project"
    )
    vision_paragraph = models.TextField(
        default=(
            "An appealing and engaging collection of original comics that helps "
            "develop and promote the GAPK Comics brand and its stories to a "
            "wider audience."
        )
    )
    vision_note = models.CharField(
        max_length=255,
        default="Built to grow from page to screen.",
    )
    vision_button_text = models.CharField(max_length=80, default="Read More")

    awards_badge = models.CharField(max_length=80, default="CHAPTER 03")
    awards_heading = models.CharField(
        max_length=200, default="Awards and Exhibitions"
    )
    awards_paragraph = models.TextField(
        default=(
            "Since 2020, GAPK Comics has continued to develop original comic "
            "stories and memorable characters. Our creative journey has been "
            "recognised through various fictional comic industry awards, "
            "nominations and exhibitions."
        )
    )
    awards_note = models.CharField(
        max_length=255,
        default="Spotlight moments & showcase milestones!",
    )
    awards_button_text = models.CharField(max_length=80, default="Read More")

    class Meta:
        verbose_name = "About Page Settings"
        verbose_name_plural = "About Page Settings"

    def __str__(self):
        return "About Page Settings"

class StoryPage(models.Model):
    tag_label = models.CharField(max_length=80, default="WHO ARE WE?")
    brand_label = models.CharField(max_length=80, default="GAPK Comics")
    read_time = models.CharField(max_length=40, default="5 min read")
    title = models.CharField(max_length=200, default="Our Story")
    subtitle = models.CharField(
        max_length=255,
        default="From a shared passion during the COVID-19 pandemic to building a creative comic brand.",
    )
    author_initial = models.CharField(max_length=5, default="G")
    author_line = models.CharField(
        max_length=200, default="By Ganesh, Ahmed, Pratham & Kripesh"
    )

    chapter_1_heading = models.CharField(
        max_length=200, default="1. The Beginning (2020)"
    )
    chapter_1_text = models.TextField(
        default=(
            "GAPK Comics began in 2020 when four friends, Ganesh, Ahmed, "
            "Pratham and Kripesh, came together with a shared passion for "
            "comics, storytelling and creativity. During the COVID-19 "
            "pandemic, they saw an opportunity to turn their creative ideas "
            "into something meaningful. What started as a small idea soon "
            "became the foundation of GAPK Comics."
        )
    )

    chapter_2_heading = models.CharField(
        max_length=200, default="2. Building Our Identity"
    )
    chapter_2_text = models.TextField(
        default=(
            "With a strong interest in comic storytelling and character "
            "development, the team began exploring creative ideas and "
            "developing unique comic concepts. Their focus was on creating "
            "interesting characters, imaginative worlds and stories that could "
            "capture the attention of readers of different ages."
        )
    )

    chapter_3_heading = models.CharField(
        max_length=200, default="3. Our Creative Journey"
    )
    chapter_3_text = models.TextField(
        default=(
            "As GAPK Comics developed, the team continued working on original "
            "characters, story concepts and comic illustrations. Each idea "
            "provided an opportunity to explore new storytelling styles and "
            "create engaging experiences for comic lovers."
        )
    )

    chapter_4_heading = models.CharField(
        max_length=200, default="4. Our Vision and Growth"
    )
    chapter_4_text = models.TextField(
        default=(
            "GAPK Comics aims to become a creative destination for comic "
            "enthusiasts. We want to introduce original stories, develop "
            "memorable characters and build a platform where readers can "
            "discover and enjoy different comic experiences. Our goal is to "
            "continue growing while staying true to the creativity and passion "
            "that started the company."
        )
    )

    chapter_5_heading = models.CharField(
        max_length=200, default="5. The Next Chapter"
    )
    chapter_5_text = models.TextField(
        default=(
            "Today, GAPK Comics looks towards the future with new ideas, "
            "creative opportunities and exciting possibilities. Through our "
            "digital platform, we aim to make our comics more accessible, "
            "introduce our stories to a wider audience and connect with people "
            "who share our passion for comics."
        )
    )
    closing_note = models.CharField(
        max_length=255,
        default="Every great story starts with an idea. At GAPK Comics, we are here to bring those ideas to life.",
    )

    aside_badge = models.CharField(max_length=80, default="GAPK COMICS")
    aside_image = models.ImageField(
        upload_to="story/",
        blank=True,
        null=True,
        help_text="Optional artwork image (defaults to the OUR STORY banner card).",
    )
    aside_banner_title = models.CharField(max_length=80, default="OUR STORY")
    aside_banner_subtitle = models.CharField(
        max_length=120, default="Founded in 2020"
    )
    aside_caption = models.CharField(
        max_length=200, default="Ganesh, Ahmed, Pratham & Kripesh"
    )

    timeline_1_label = models.CharField(max_length=30, default="2020")
    timeline_1_text = models.CharField(
        max_length=200, default="Started during the pandemic with shared ideas"
    )
    timeline_2_label = models.CharField(max_length=30, default="CREATIVE")
    timeline_2_text = models.CharField(
        max_length=200, default="Original characters, worlds & comic art"
    )
    timeline_3_label = models.CharField(max_length=30, default="NEXT")
    timeline_3_text = models.CharField(
        max_length=200, default="Growing stories across comics & film"
    )

    class Meta:
        verbose_name = "Story Page Settings"
        verbose_name_plural = "Story Page Settings"

    def __str__(self):
        return "Story Page Settings"

class VisionPage(models.Model):
    tag_label = models.CharField(max_length=80, default="VISION & PROJECT")
    brand_label = models.CharField(max_length=80, default="GAPK Frames")
    read_time = models.CharField(max_length=40, default="4 min read")
    title = models.CharField(
        max_length=200, default="Our Vision & The Project"
    )
    subtitle = models.TextField(
        default=(
            "An appealing and engaging collection of original comics that "
            "helps develop and promote the GAPK Comics brand and its stories "
            "to a wider audience."
        )
    )
    author_initial = models.CharField(max_length=5, default="G")
    author_line = models.CharField(
        max_length=200, default="By Ganesh, Ahmed, Pratham & Kripesh"
    )

    section_1_heading = models.CharField(
        max_length=200, default="1. Our Vision"
    )
    section_1_p1 = models.TextField(
        default=(
            "Since its establishment in 2020, GAPK Comics has been driven by "
            "the passion and creativity of four friends: Ganesh, Ahmed, "
            "Pratham and Kripesh. What started as a shared idea during the "
            "COVID-19 pandemic has grown into a creative comic brand focused "
            "on developing unique characters, imaginative stories and engaging "
            "comic experiences."
        )
    )
    section_1_p2 = models.TextField(
        default=(
            "Our vision is to bring these stories to life through an online "
            "platform where comic lovers can explore different characters, "
            "discover exciting storylines and enjoy the creative world of GAPK "
            "Comics."
        )
    )

    section_2_heading = models.CharField(
        max_length=200, default="2. The Project"
    )
    section_2_intro = models.TextField(
        default=(
            "GAPK Frames bridges the gap between independent comic publishing "
            "and screen storytelling through four core pillars:"
        )
    )
    pillar_1_title = models.CharField(
        max_length=120, default="Live-Action Short Film:"
    )
    pillar_1_text = models.TextField(
        default=(
            "A cinematic adaptation based on our original GAPK Comics "
            "characters and universe."
        )
    )
    pillar_2_title = models.CharField(
        max_length=120, default="Proof of Concept:"
    )
    pillar_2_text = models.TextField(
        default=(
            "Designed as a creative launchpad for future television series or "
            "feature film development."
        )
    )
    pillar_3_title = models.CharField(
        max_length=120, default="Creator & Reader Community:"
    )
    pillar_3_text = models.TextField(
        default=(
            "A shared digital space where readers, fans, and creators can "
            "connect through their love for comics."
        )
    )
    pillar_4_title = models.CharField(
        max_length=120, default="Full Producer Pitch Deck:"
    )
    pillar_4_text = models.TextField(
        default=(
            "Complete world-building bibles, character sheets, story "
            "treatments, and production materials ready for collaborators and "
            "producers."
        )
    )

    section_3_heading = models.CharField(
        max_length=200, default="3. From Page to Screen"
    )
    section_3_text = models.TextField(
        default=(
            "Every panel in GAPK Comics is crafted with visual pacing, "
            "expressive character arcs, and cinematic framing in mind—making "
            "our stories ready to grow from digital issues into live-action "
            "frames."
        )
    )
    closing_note = models.CharField(
        max_length=255,
        default="Built to grow from comic panels to the big screen!",
    )

    aside_badge = models.CharField(max_length=80, default="THE PROJECT")
    aside_image = models.ImageField(
        upload_to="vision/",
        blank=True,
        null=True,
        help_text="Optional artwork image (defaults to the PAGE TO SCREEN banner card).",
    )
    aside_banner_title = models.CharField(
        max_length=80, default="PAGE TO SCREEN"
    )
    aside_banner_subtitle = models.CharField(
        max_length=140, default="Comics • Short Film • Pitch Deck"
    )
    aside_caption = models.CharField(
        max_length=200, default="GAPK Frames Creative Roadmap"
    )

    class Meta:
        verbose_name = "Vision Page Settings"
        verbose_name_plural = "Vision Page Settings"

    def __str__(self):
        return "Vision Page Settings"

class AwardsPage(models.Model):
    tag_label = models.CharField(max_length=80, default="RECOGNITION")
    year_range = models.CharField(max_length=40, default="2020 – 2026")
    read_time = models.CharField(max_length=40, default="4 min read")
    title = models.CharField(
        max_length=200, default="Awards and Exhibitions"
    )
    subtitle = models.TextField(
        default=(
            "Since 2020, GAPK Comics has continued to develop original comic "
            "stories and memorable characters. Our creative journey has been "
            "recognised through various fictional comic industry awards, "
            "nominations and exhibitions."
        )
    )
    author_initial = models.CharField(max_length=5, default="G")
    author_line = models.CharField(
        max_length=200, default="By Ganesh, Ahmed, Pratham & Kripesh"
    )

    section_1_heading = models.CharField(
        max_length=200, default="1. Industry Awards & Honours"
    )
    section_1_intro = models.TextField(
        default=(
            "From bold character design to expressive panel storytelling, "
            "GAPK Comics has earned standout recognition across independent "
            "comic award showcases:"
        )
    )
    award_1_title = models.CharField(
        max_length=140, default="2022 Indie Panel Honours:"
    )
    award_1_text = models.TextField(
        default=(
            "Winner — Best Emerging Comic Collective (recognising our "
            "collaborative lockdown-to-launch creative journey)."
        )
    )
    award_2_title = models.CharField(
        max_length=140, default="2024 OzInk Sequential Art Awards:"
    )
    award_2_text = models.TextField(
        default=(
            "Winner — Favourite Original Character Concept & Visual "
            "World-Building."
        )
    )
    award_3_title = models.CharField(
        max_length=140, default="2025 FrameCraft Storytelling Prize:"
    )
    award_3_text = models.TextField(
        default=(
            "Winner — Best Page-to-Screen Story Adaptation Concept for GAPK "
            "Frames."
        )
    )

    section_2_heading = models.CharField(
        max_length=200, default="2. Official Nominations"
    )
    section_2_intro = models.TextField(
        default=(
            "Alongside our major wins, several issues and character arcs "
            "from the GAPK universe have been shortlisted by readers and "
            "independent comic panels:"
        )
    )
    nomination_1_title = models.CharField(
        max_length=140, default="2021 New Voices Comic Showcase:"
    )
    nomination_1_text = models.TextField(
        default="Finalist — Best Debut Independent Issue."
    )
    nomination_2_title = models.CharField(
        max_length=140, default="2023 Southern Cross Zine & Comic Fest:"
    )
    nomination_2_text = models.TextField(
        default="Nominee — Best Ensemble Storytelling & Cover Art Direction."
    )
    nomination_3_title = models.CharField(
        max_length=140, default="2026 Digital Frames Guild Awards:"
    )
    nomination_3_text = models.TextField(
        default=(
            "Nominee — Best Interactive Comic Universe & Producer Pitch "
            "Presentation."
        )
    )

    section_3_heading = models.CharField(
        max_length=200, default="3. Exhibitions & Community Showcases"
    )
    section_3_intro = models.TextField(
        default=(
            "Beyond awards, bringing our artwork directly to readers has "
            "always been at the heart of GAPK Comics. Our original concept "
            "boards, character turnarounds, and printed panels have been "
            "featured in creative showcases:"
        )
    )
    exhibition_1_title = models.CharField(
        max_length=160,
        default="2022 “Panels in Isolation” Digital Art Showcase:",
    )
    exhibition_1_text = models.TextField(
        default=(
            "Featured virtual gallery highlighting independent comics created "
            "during 2020–2022."
        )
    )
    exhibition_2_title = models.CharField(
        max_length=160, default="2024 Sydney Indie Comic & Zine Expo:"
    )
    exhibition_2_text = models.TextField(
        default=(
            "Live creator booth featuring early sketches, character posters, "
            "and Q&A sessions with the four founders."
        )
    )
    exhibition_3_title = models.CharField(
        max_length=160,
        default="2025 “From Ink to Frame” Visual Storytelling Exhibition:",
    )
    exhibition_3_text = models.TextField(
        default=(
            "Group exhibition exploring how comic storyboards evolve into "
            "live-action short films."
        )
    )

    section_4_heading = models.CharField(
        max_length=200, default="4. Looking Ahead"
    )
    section_4_text = models.TextField(
        default=(
            "Every nomination, trophy, and gallery wall fuels the next story "
            "we tell. As GAPK Frames expands into live-action short film "
            "production and digital storytelling, we continue building worlds "
            "worth celebrating."
        )
    )
    closing_note = models.CharField(
        max_length=255,
        default="Every panel on the wall started as a sketch between four friends!",
    )

    aside_badge = models.CharField(max_length=80, default="HALL OF FAME")
    aside_image = models.ImageField(
        upload_to="awards/",
        blank=True,
        null=True,
        help_text="Optional artwork/trophy image (defaults to the HALL OF FAME banner card).",
    )
    aside_banner_title = models.CharField(
        max_length=80, default="3 WINS • 6+ SHOWCASES"
    )
    aside_banner_subtitle = models.CharField(
        max_length=140, default="Awards, Nominations & Exhibitions (2020–2026)"
    )
    aside_caption = models.CharField(
        max_length=200, default="GAPK Comics Creative Milestones"
    )

    class Meta:
        verbose_name = "Awards Page Settings"
        verbose_name_plural = "Awards Page Settings"

    def __str__(self):
        return "Awards Page Settings"

