# website/views.py

from django.contrib import messages
from django.db.models import Prefetch
from django.shortcuts import redirect, render
from django.utils import timezone
from .forms import VisitBookingForm
from .models import FAQCategory, FAQItem, VisitBooking


def home(request):
    return render(request, 'website/home.html')


def services(request):
    return render(request, 'website/services.html')


def how_it_works(request):
    return render(request, 'website/how_it_works.html')


def pricing(request):
    return render(request, 'website/pricing.html')


def about(request):
    return render(request, 'website/about.html')


def faq(request):
    categories = FAQCategory.objects.filter(is_active=True).prefetch_related(
        Prefetch('items', queryset=FAQItem.objects.filter(is_active=True))
    )
    return render(request, 'website/faq.html', {'categories': categories})


def contact(request):
    if request.method == 'POST':
        form = VisitBookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Your visit request has been received. We'll confirm your slot on WhatsApp within an hour."
            )
            return redirect('website:contact')
    else:
        initial = {}
        garment_param = request.GET.get('garment')
        valid_garments = [choice[0] for choice in VisitBooking.GARMENT_CHOICES]
        if garment_param in valid_garments:
            initial['garment'] = garment_param
        form = VisitBookingForm(initial=initial)

    time_slots = [
        ('Morning (10-12)', 'Morning', '10–12'),
        ('Afternoon (1-3)', 'Afternoon', '1–3'),
        ('Evening (4-6)', 'Evening', '4–6'),
        ('Late (6-8)', 'Late', '6–8'),
    ]

    context = {
        'form': form,
        'garment_choices': [choice[0] for choice in VisitBooking.GARMENT_CHOICES],
        'time_slots': time_slots,
        'today': timezone.localdate().isoformat(),
    }
    return render(request, 'website/contact.html', context)