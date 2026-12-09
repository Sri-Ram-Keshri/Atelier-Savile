# website/models.py
from django.db import models


class FAQCategory(models.Model):
    title = models.CharField(max_length=120, help_text="e.g. Booking & Visits")
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers appear first")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'FAQ Category'
        verbose_name_plural = 'FAQ Categories'

    def __str__(self):
        return self.title


class FAQItem(models.Model):
    category = models.ForeignKey(
        FAQCategory,
        on_delete=models.CASCADE,
        related_name='items'
    )
    question = models.CharField(max_length=255)
    answer = models.TextField()
    order = models.PositiveIntegerField(default=0, help_text="Lower numbers appear first")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order', 'id']
        verbose_name = 'FAQ Item'
        verbose_name_plural = 'FAQ Items'

    def __str__(self):
        return self.question

    

class VisitBooking(models.Model):
    GARMENT_CHOICES = [
        ('2-Piece Suits', '2-Piece Suits'),
        ('Formal Shirts', 'Formal Shirts'),
        ('Trousers & Pants', 'Trousers & Pants'),
        ('Kurta Sets', 'Kurta Sets'),
        ('Bandhgala & Sherwani', 'Bandhgala & Sherwani'),
        ('Blouse & Ethnic Wear', 'Blouse & Ethnic Wear'),
    ]

    TIME_SLOT_CHOICES = [
        ('Morning (10-12)', 'Morning (10–12)'),
        ('Afternoon (1-3)', 'Afternoon (1–3)'),
        ('Evening (4-6)', 'Evening (4–6)'),
        ('Late (6-8)', 'Late (6–8)'),
    ]

    STATUS_CHOICES = [
        ('New', 'New'),
        ('Confirmed', 'Confirmed'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    full_name = models.CharField(max_length=120)
    mobile_number = models.CharField(max_length=15)
    garment = models.CharField(
        max_length=50,
        choices=GARMENT_CHOICES,
        default='2-Piece Suits'
    )
    preferred_date = models.DateField()
    area_pincode = models.CharField(max_length=120)
    preferred_time = models.CharField(
        max_length=30,
        choices=TIME_SLOT_CHOICES,
        default='Morning (10-12)'
    )
    notes = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='New'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Visit Booking'
        verbose_name_plural = 'Visit Bookings'

    def __str__(self):
        return f"{self.full_name} — {self.garment} ({self.preferred_date})"
    