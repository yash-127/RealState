from django.db import models
from django.contrib.auth.models import User

class Listing(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)

    title = models.CharField(max_length=200, null=True, blank=True)
    purpose = models.CharField(max_length=20, null=True, blank=True)  # Sell / Rent / Lease
    property_type = models.CharField(max_length=100, null=True, blank=True)

    price = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    address = models.CharField(max_length=255, null=True, blank=True)
    city = models.CharField(max_length=100, null=True, blank=True)

    bhk = models.CharField(max_length=20, null=True, blank=True)
    bathrooms = models.CharField(max_length=10, null=True, blank=True)
    area = models.IntegerField(null=True, blank=True)
    furnishing = models.CharField(max_length=50, null=True, blank=True)

    description = models.TextField(blank=True, null=True)

    date_posted = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else "Untitled Listing"
    
    def formatted_price(self):
        price = self.price or 0

        # 1 Crore and above
        if price >= 10_000_000:
                return f"{int(price/10000000)} Cr"

        # 1 Lakh and above
        if price >= 100_000:
                return f"{int(price/100000)} Lac"

        # Below 1 lakh → use comma format
        return f"{price:,.0f}"



class ListingImage(models.Model):
    listing = models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name="images"
    )
    image = models.ImageField(upload_to='listing_images/')


    def __str__(self):
        return f"Image for {self.listing.title}"


class Message(models.Model):
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name="sent_messages")
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name="received_messages")
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Msg from {self.sender} to {self.receiver}"