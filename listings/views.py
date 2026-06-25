from django.shortcuts import render, redirect
from .models import Message, Listing, ListingImage
from django.contrib.auth.models import User
from django.db.models import Q
from .checkers import require_frontend_user, require_dashboard_user
from django.contrib import messages
from django.db.models import Max

@require_frontend_user
def add_property(request):
    user_id = request.COOKIES.get("frontend_user")
    frontend_user = None

    if user_id:
        try:
            frontend_user = User.objects.get(id=user_id)
        except:
            frontend_user = None

    if request.method == "POST":
        if not frontend_user:
            return redirect("home")

        listing = Listing.objects.create(
            user=frontend_user,
            title=request.POST.get("title"),
            purpose=request.POST.get("purpose"),
            property_type=request.POST.get("property_type"),
            price=request.POST.get("price"),
            address=request.POST.get("address"),
            city=request.POST.get("city"),
            bhk=request.POST.get("bhk"),
            bathrooms=request.POST.get("bathrooms"),
            area=request.POST.get("area"),
            furnishing=request.POST.get("furnishing"),
            description=request.POST.get("description"),
        )

      
        images = request.FILES.getlist("images")
        for img in images:
            ListingImage.objects.create(listing=listing, image=img)

        return redirect("home")

    return render(request, "listings/add_property.html", {
        "frontend_user": frontend_user
    })


def home(request):

    user_id = request.COOKIES.get("frontend_user")
    frontend_user = None
    if user_id:
        try:
            frontend_user = User.objects.get(id=user_id)
        except:
            frontend_user = None
    listings = Listing.objects.exclude(user=frontend_user).prefetch_related("images")
    locations = Listing.objects.values_list("city", flat=True).distinct()

    return render(request, "listings/home.html", {
        "frontend_user": frontend_user,
        "listings": listings,
        "locations": locations,
    })


@require_frontend_user
def profile(request):
    user_id = request.COOKIES.get("frontend_user")
    user = None
    if user_id:
        try:
            frontend_user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            frontend_user = None

    if user_id:
        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            user = None

    if not user:
        return redirect("home")

    my_listings = Listing.objects.filter(user=user).prefetch_related("images")

    return render(request, "listings/profile.html", {
        "user": user,
        "my_listings": my_listings,
        "frontend_user": frontend_user,
    })


@require_frontend_user
def property_show(request, id):
    listing = Listing.objects.get(id=id)

    frontend_user = None
    user_id = request.COOKIES.get("frontend_user")

    if user_id:
        try:
            frontend_user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            frontend_user = None

    return render(request, "listings/property_show.html", {
        "listing": listing,
        "frontend_user": frontend_user,
    })


@require_frontend_user
def edit_property(request, id):
 
    try:
        listing = Listing.objects.get(id=id)
    except Listing.DoesNotExist:
        return redirect("profile")

 
    user_id = request.COOKIES.get("frontend_user")
    frontend_user = None

    if user_id:
        try:
            frontend_user = User.objects.get(id=user_id)
        except:
            frontend_user = None


    if not frontend_user or listing.user != frontend_user:
        return redirect("profile")

  
    if request.method == "POST":
        listing.title = request.POST.get("title")
        listing.purpose = request.POST.get("purpose")
        listing.property_type = request.POST.get("property_type")
        listing.price = request.POST.get("price")
        listing.address = request.POST.get("address")
        listing.city = request.POST.get("city")
        listing.bhk = request.POST.get("bhk")
        listing.bathrooms = request.POST.get("bathrooms")
        listing.area = request.POST.get("area")
        listing.furnishing = request.POST.get("furnishing")
        listing.description = request.POST.get("description")
        listing.save()

      
        new_imgs = request.FILES.getlist("images")
        for img in new_imgs:
            ListingImage.objects.create(listing=listing, image=img)

        return redirect("profile")

   
    return render(request, "listings/edit_property.html", {
        "listing": listing,
        "frontend_user": frontend_user,
    })


@require_frontend_user
def delete_property(request, id):
    try:
        listing = Listing.objects.get(id=id)
    except Listing.DoesNotExist:
        return redirect("profile")

    if request.user != listing.user:
        return redirect("profile")

    listing.delete()
    return redirect("profile")

@require_frontend_user
def send_message(request):
    if request.method == "POST":
        sender_id = request.POST.get("sender_id")
        receiver_id = request.POST.get("receiver_id")
        listing_id = request.POST.get("listing_id")
        text = request.POST.get("message")

        Message.objects.create(
            sender_id=sender_id,
            receiver_id=receiver_id,
            listing_id=listing_id,
            content=text
        )

        return redirect("property_show", id=listing_id)


@require_frontend_user
def search_listings(request):

    user_id = request.COOKIES.get("frontend_user")
    frontend_user = None

    if user_id:
        try:
            frontend_user = User.objects.get(id=user_id)
        except:
            frontend_user = None
    listings = Listing.objects.exclude(user=frontend_user).prefetch_related("images")


    location = request.GET.get("location")
    property_type = request.GET.get("property-type")
    bhk = request.GET.get("bhk")
    budget = request.GET.get("budget")

 
    if location:
        listings = listings.filter(city__iexact=location)


    if property_type:

        type_map = {
            "flat": "Apartment / Flat",
            "villa": "Independent House / Villa",
            "plot": "Plot / Land"
        }
        mapped_type = type_map.get(property_type.lower())
        if mapped_type:
            listings = listings.filter(property_type__iexact=mapped_type)


    if bhk:
  
        bhk_val = f"{bhk} BHK"
        listings = listings.filter(bhk__iexact=bhk_val)

    # Filter by budget
    if budget:
        price = None
        if budget == "50L":
            listings = listings.filter(price__lte=50_00_000)  # <= 50 Lakhs
        elif budget == "1Cr":
            listings = listings.filter(price__gte=50_00_001, price__lte=1_00_00_000)
        elif budget == "1Cr+":
            listings = listings.filter(price__gte=1_00_00_001)
        elif budget == "30L":
            listings = listings.filter(price__gte=10_00_001, price__lte=30_00_000)
        # Add more ranges if needed

    # Unique locations for dropdown
    locations = Listing.objects.values_list("city", flat=True).distinct()

    return render(request, "listings/search_results.html", {
        "listings": listings,
        "locations": locations,
        "frontend_user": frontend_user,
    })

def dashboard_login_page(request):
    dashboard_user = request.COOKIES.get("dashboard_user")

   
    if dashboard_user:
        return redirect("dashboard_home")

   
    return render(request, "listings/dashboard_login.html")

@require_dashboard_user


def dashboard_home(request):
    user_id = request.COOKIES.get("dashboard_user")
    if not user_id:
        return redirect("/?login_error=Login required")

    try:
        dashboard_user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        return redirect("/?login_error=User not found")

    listings = Listing.objects.filter(user=dashboard_user)

    conversation_groups = (
        Message.objects
        .filter(receiver=dashboard_user)
        .values("listing", "sender")
        .annotate(last_msg_id=Max("id"))
    )

    last_message_ids = [group["last_msg_id"] for group in conversation_groups]

    messages = Message.objects.filter(id__in=last_message_ids).order_by("-created_at")

    context = {
        "dashboard_user": dashboard_user,
        "listings": listings,
        "messages": messages,
    }

    return render(request, "listings/dashboard_home.html", context)


@require_dashboard_user
def dashboard_edit_property(request, id):
  
    try:
        listing = Listing.objects.get(id=id)
    except Listing.DoesNotExist:
        return redirect("profile")

    user_id = request.COOKIES.get("dashboard_user")
    dashboard_user = None

    if user_id:
        try:
            dashboard_user = User.objects.get(id=user_id)
        except:
            dashboard_user = None

    if not dashboard_user or listing.user != dashboard_user:
        return redirect("profile")

    if request.method == "POST":
        listing.title = request.POST.get("title")
        listing.purpose = request.POST.get("purpose")
        listing.property_type = request.POST.get("property_type")
        listing.price = request.POST.get("price")
        listing.address = request.POST.get("address")
        listing.city = request.POST.get("city")
        listing.bhk = request.POST.get("bhk")
        listing.bathrooms = request.POST.get("bathrooms")
        listing.area = request.POST.get("area")
        listing.furnishing = request.POST.get("furnishing")
        listing.description = request.POST.get("description")
        listing.save()

        new_imgs = request.FILES.getlist("images")
        for img in new_imgs:
            ListingImage.objects.create(listing=listing, image=img)

        return redirect("dashboard_home")

    return render(request, "listings/dashboard_edit_property.html", {
        "listing": listing,
        "dashboard_user": dashboard_user,
    })



@require_dashboard_user
def dashboard_add_property(request):
    user_id = request.COOKIES.get("dashboard_user")
    dashboard_user = None

    if user_id:
        try:
            dashboard_user = User.objects.get(id=user_id)
        except:
            dashboard_user = None

    if request.method == "POST":
        if not dashboard_user:
            return redirect("home")

      
        listing = Listing.objects.create(
            user=dashboard_user,
            title=request.POST.get("title"),
            purpose=request.POST.get("purpose"),
            property_type=request.POST.get("property_type"),
            price=request.POST.get("price"),
            address=request.POST.get("address"),
            city=request.POST.get("city"),
            bhk=request.POST.get("bhk"),
            bathrooms=request.POST.get("bathrooms"),
            area=request.POST.get("area"),
            furnishing=request.POST.get("furnishing"),
            description=request.POST.get("description"),
        )

     
        images = request.FILES.getlist("images")
        for img in images:
            ListingImage.objects.create(listing=listing, image=img)

        return redirect("dashboard_home")

    return render(request, "listings/dashboard_add_property.html", {
        "dashboard_user": dashboard_user
    })




@require_dashboard_user
def dashboard_property_show(request, id):
    listing = Listing.objects.get(id=id)

    dashboard_user = None
    user_id = request.COOKIES.get("dashboard_user")

    if user_id:
        try:
            dashboard_user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            dashboard_user = None

    return render(request, "listings/dashboard_property_show.html", {
        "listing": listing,
        "dashboard_user": dashboard_user
    })


@require_dashboard_user
def dashboard_edit_profile(request):
    dashboard_user_id = request.COOKIES.get("dashboard_user")

    if not dashboard_user_id:
        return redirect("dashboard")

    try:
        user = User.objects.get(id=dashboard_user_id)
        profile = user.profile
    except User.DoesNotExist:
        return redirect("dashboard")

    if request.method == "POST":
        user.first_name = request.POST.get("first_name")
        user.last_name = request.POST.get("last_name")
        user.email = request.POST.get("email")
        user.save()

        profile.role = request.POST.get("role")
        profile.phone = request.POST.get("phone")
        profile.save()

        return redirect("dashboard_home")

    return render(request, "listings/edit_profile.html", {
        "dashboard_user": user,  
        "profile": profile,     
    })



@require_dashboard_user
def dashboard_delete_property(request, id):
    try:
        listing = Listing.objects.get(id=id)
    except Listing.DoesNotExist:
        return redirect("profile")

    if request.user != listing.user:
        return redirect("profile")

    listing.delete()
    return redirect("profile")


@require_dashboard_user
def change_password(request):
    if request.method == "POST":
        user_id = request.COOKIES.get("dashboard_user")

        if not user_id:
            messages.error(request, "You must be logged in.")
            return redirect("/admin_control/")

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            messages.error(request, "User not found.")
            return redirect("/admin_control/")

        current = request.POST.get("current_password")
        new = request.POST.get("new_password")
        confirm = request.POST.get("confirm_password")

        if not user.check_password(current):
            messages.error(request, "Current password incorrect.")
            return redirect("/admin_control/")

        if new != confirm:
            messages.error(request, "New passwords do not match.")
            return redirect("/admin_control/")

        user.set_password(new)
        user.save()

        messages.success(request, "Password updated successfully!")
        return redirect("/admin_control/")

    return redirect("/admin_control/")



@require_dashboard_user
def conversation(request, listing_id, user_id):
    owner_id = request.COOKIES.get("dashboard_user")  # FIXED
    try:
        user = User.objects.get(id=owner_id)
     
    except User.DoesNotExist:
        return redirect("dashboard")

    if not owner_id:
        return redirect("/") 

    owner = User.objects.get(id=owner_id)
    buyer = User.objects.get(id=user_id)
    listing = Listing.objects.get(id=listing_id)
    
    # Get conversation between owner & buyer for this listing
    chat = Message.objects.filter(
        listing=listing,
        sender__in=[owner, buyer],
        receiver__in=[owner, buyer]
    ).order_by("created_at")

    if request.method == "POST":
        content = request.POST.get("content")
        if content.strip():
            Message.objects.create(
                sender=owner,
                receiver=buyer,
                listing=listing,
                content=content
            )
        return redirect("conversation", listing_id=listing_id, user_id=user_id)

    return render(request, "listings/conversation.html", {
        "chat": chat,
        "owner": owner,
        "buyer": buyer,
        "listing": listing,
        "dashboard_user": user,
    })
