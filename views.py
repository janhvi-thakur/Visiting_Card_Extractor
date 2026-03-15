from django.shortcuts import render, redirect
from .forms import CardUploadForm
from .models import BusinessCard
from .utils import ocr_image, extract_fields

def upload_card(request):
    if request.method == "POST":
        form = CardUploadForm(request.POST, request.FILES)
        if form.is_valid():
            card = form.save()  # saves image first

            text = ocr_image(card.uploaded_image.path)
            data = extract_fields(text)
            print("testing_by_indrayani",text)

            for k, v in data.items():
                setattr(card, k, v)

            card.save()
            return redirect("/history/")
    else:
        form = CardUploadForm()

    return render(request, "cards/upload.html", {"form": form})

def history(request):
    cards = BusinessCard.objects.all().order_by("-created_at")
    return render(request, "cards/history.html", {"cards": cards})
