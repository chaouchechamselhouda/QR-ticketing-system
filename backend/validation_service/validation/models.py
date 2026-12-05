import uuid
from django.db import models


class TicketValidation(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    ticket_code = models.UUIDField()

    status = models.CharField(max_length=20)

    checked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.ticket_code)