from django.db import models
from urllib.parse import quote


class Player(models.Model):
    class Role(models.TextChoices):
        BATSMAN = "BATSMAN", "Batsman"
        BOWLER = "BOWLER", "Bowler"

    name = models.CharField(max_length=100)
    role = models.CharField(max_length=10, choices=Role.choices)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    phone = models.CharField(max_length=20)
    photo = models.ImageField(upload_to="players/", blank=True, null=True)

    def __str__(self) -> str:
        return f"{self.name} ({self.get_role_display()})"

    def whatsapp_phone(self) -> str:
        """
        WhatsApp expects an international phone number without '+' or spaces.
        Example: +91 98765 43210 -> 919876543210
        """
        return "".join(ch for ch in self.phone if ch.isdigit())

    def whatsapp_link(self) -> str:
        phone = self.whatsapp_phone()
        message = (
            f"Hello {self.name}, I saw your profile on CricHire and want to hire you for {self.price}."
        )
        return f"https://wa.me/{phone}?text={quote(message)}"

