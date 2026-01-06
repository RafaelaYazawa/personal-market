from django.db import models

# Create your models here.
class Asset(models.Model):
    symbol = models.CharField(
        max_length=20,
        unique=True
    )
    name = models.CharField(
        max_length=150
    )
    asset_type = models.CharField(
        max_length=50,
        help_text="e.g stock, etf, crypto"
    )
    industry = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        help_text="e.g tech, healthcare, energy"
    )

    def __str__(self):
        return self.symbol

class DailyMarketData(models.Model):
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name="daily_data")
    date = models.DateField()
    open_price = models.DecimalField(max_digits=15, decimal_places=6)
    highest_price = models.DecimalField(max_digits=15, decimal_places=6)
    lowest_price = models.DecimalField(max_digits=15, decimal_places=6)
    closing_price = models.DecimalField(max_digits=15, decimal_places=6)

    class Meta:
        unique_together = ("asset", "date")
        ordering=["-date"]
