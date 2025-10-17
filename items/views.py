# ...existing code...
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse
from .models import Item
from .forms import ItemForm, ClaimForm
from allauth.socialaccount.models import SocialAccount

def get_google_account(user):
    """
    Return the user's Google SocialAccount (or None).
    """
    if not user or not getattr(user, "is_authenticated", False):
        return None
    return SocialAccount.objects.filter(user=user, provider="google").first()

def item_list(request):
    """
    List all items. Optional ?q= search can be implemented in templates/views later.
    """
    items = Item.objects.all().order_by("-id")
    return render(request, "items/item_list.html", {"items": items})

def item_detail(request, item_id):
    """
    Show item detail. Provide current user's google account (if any) for template use.
    """
    item = get_object_or_404(Item, id=item_id)
    google_account = get_google_account(request.user)
    return render(request, "items/item_detail.html", {"item": item, "google_account": google_account})

@login_required
def post_item(request):
    """
    Create a new lost item post. Owner is set to the logged-in user.
    """
    if request.method == "POST":
        form = ItemForm(request.POST, request.FILES)
        if form.is_valid():
            item = form.save(commit=False)
            item.owner = request.user
            item.save()
            messages.success(request, "Item posted successfully.")
            return redirect(reverse("item_list"))
        messages.error(request, "Please correct the errors below.")
    else:
        form = ItemForm()
    return render(request, "items/item_form.html", {"form": form})

@login_required
def claim_item(request, item_id):
    """
    Claim an item: set claimed_by to the current user.
    """
    item = get_object_or_404(Item, id=item_id)
    if item.claimed_by and item.claimed_by != request.user:
        messages.error(request, "This item has already been claimed.")
        return redirect(reverse("item_detail", args=[item.id]))

    if request.method == "POST":
        form = ClaimForm(request.POST)
        if form.is_valid():
            item.claimed_by = request.user
            # if your model has claimed_at or status fields, set them here
            item.save()
            messages.success(request, "You have claimed this item.")
            return redirect(reverse("item_detail", args=[item.id]))
        messages.error(request, "Please correct the errors below.")
    else:
        form = ClaimForm()
    return render(request, "items/claim_form.html", {"form": form, "item": item})
# ...existing code...