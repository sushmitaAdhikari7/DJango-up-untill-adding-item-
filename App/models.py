from django.db import models
from django.core.validators import MinValueValidator

class StationeryItem(models.Model):
    name = models.CharField(max_length=100)
    item_code = models.CharField(max_length=20, unique=True)
    category = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class StationeryStock(models.Model):
    item = models.ForeignKey(
        StationeryItem,
        on_delete=models.CASCADE,
        related_name='stocks'
    )

    # Choices for stock type
    STOCK_TYPE_CHOICES = [
        ('Purchase', 'Purchase'),
        ('Sale', 'Sale'),
    ]

    year = models.CharField(max_length=4)
    stock_type = models.CharField(max_length=20, choices=STOCK_TYPE_CHOICES)

    quantity = models.IntegerField(
        validators=[MinValueValidator(0)],
        help_text="Enter quantity (must be 0 or more)"
    )

    status = models.CharField(max_length=20, editable=False)  # Auto calculated

    def save(self, *args, **kwargs):
        # Professional logic: If quantity > 0 → In Stock, else → Out of Stock
        if self.quantity > 0:
            self.status = "In Stock"
        else:
            self.status = "Out of Stock"

        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.item.name} | {self.stock_type} | Qty: {self.quantity}"