from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from doc_management.models import DocumentContainer


class Command(BaseCommand):
    help = "Rapport des echeances de revision documentaire GRC"

    def handle(self, *args, **options):
        today = timezone.localdate()

        documents = DocumentContainer.objects.filter(
            next_review_date__isnull=False
        ).order_by("next_review_date")

        counters = {
            "overdue": 0,
            "due_7": 0,
            "due_15": 0,
            "due_30": 0,
            "later": 0,
        }

        for document in documents:
            days = (document.next_review_date - today).days

            if days < 0:
                status = "EN RETARD"
                counters["overdue"] += 1
            elif days <= 7:
                status = "J-7"
                counters["due_7"] += 1
            elif days <= 15:
                status = "J-15"
                counters["due_15"] += 1
            elif days <= 30:
                status = "J-30"
                counters["due_30"] += 1
            else:
                status = "PLANIFIE"
                counters["later"] += 1

            self.stdout.write(
                f"{document.ref_id or document.pk} | "
                f"{document.name} | "
                f"{document.next_review_date} | "
                f"{status}"
            )

        self.stdout.write("\nSYNTHESE GRC")
        self.stdout.write(f"Documents en retard : {counters['overdue']}")
        self.stdout.write(f"Echeance J-7 : {counters['due_7']}")
        self.stdout.write(f"Echeance J-15 : {counters['due_15']}")
        self.stdout.write(f"Echeance J-30 : {counters['due_30']}")
        self.stdout.write(f"Echeances ulterieures : {counters['later']}")
