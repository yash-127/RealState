from django.contrib import admin
from django.utils.html import format_html
from .models import Message, Listing, ListingImage


# -----------------------------
# INLINE for Multiple Images
# -----------------------------
class ListingImageInline(admin.TabularInline):
    model = ListingImage
    extra = 5
    fields = ("image", "preview")
    readonly_fields = ("preview",)

    def preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="80" style="object-fit:cover;" />', obj.image.url)
        return "No Image"


# -----------------------------
# SEPARATE ADMIN PAGE for ListingImage
# -----------------------------
@admin.register(ListingImage)
class ListingImageAdmin(admin.ModelAdmin):
    list_display = ("id", "listing", "image_preview")

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" width="60" style="object-fit:cover;" />', obj.image.url)
        return "No Image"

    image_preview.short_description = "Preview"


# -----------------------------
# LISTING ADMIN
# -----------------------------
@admin.register(Listing)
class ListingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "thumbnail",
        "title",
        "purpose",
        "property_type",
        "price",
        "address",
        "city",
        "bhk",
        "bathrooms",
        "area",
        "furnishing",
        "user",
        "date_posted",
    )
    list_display_links = ("title",) 
    inlines = [ListingImageInline]

    def thumbnail(self, obj):
        first_image = obj.images.first()   # uses related_name="images"
        if first_image:
            return format_html(
                '<img src="{}" width="60" height="60" style="object-fit:cover;border-radius:6px;" />',
                first_image.image.url
            )
        return "No Image"

    thumbnail.short_description = "Image"


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'sender', 'receiver', 'content', 'created_at')
    search_fields = ('sender__username', 'receiver__username', 'content')
    list_filter = ('created_at',)