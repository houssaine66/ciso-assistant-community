from django.db import models
from django.core.validators import MinValueValidator
from django.utils.translation import gettext_lazy as _
from core.base_models import AbstractBaseModel
from iam.models import FolderMixin


class GRCBase(AbstractBaseModel, FolderMixin):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    created_at_grc = models.DateTimeField(auto_now_add=True)

    class Meta:
        abstract = True


class Committee(GRCBase):
    frequency_months = models.PositiveIntegerField(
        default=3,
        validators=[MinValueValidator(1)]
    )
    chair = models.ForeignKey(
        "core.Actor",
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )


class CommitteeMeeting(GRCBase):
    committee = models.ForeignKey(
        Committee,
        on_delete=models.CASCADE,
        related_name="meetings"
    )
    scheduled_at = models.DateTimeField()
    agenda = models.TextField(blank=True)
    minutes = models.TextField(blank=True)
    status = models.CharField(
        max_length=20,
        choices=[
            ("planned", "Planned"),
            ("held", "Held"),
            ("validated", "Validated"),
        ],
        default="planned"
    )


class CommitteeDecision(GRCBase):
    meeting = models.ForeignKey(
        CommitteeMeeting,
        on_delete=models.CASCADE,
        related_name="decisions"
    )
    responsible = models.ForeignKey(
        "core.Actor",
        null=True,
        blank=True,
        on_delete=models.SET_NULL
    )
    due_date = models.DateField(null=True, blank=True)
    completed = models.BooleanField(default=False)


class StrategicAxis(GRCBase):
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)


class StrategicObjective(GRCBase):
    axis = models.ForeignKey(
        StrategicAxis,
        on_delete=models.CASCADE,
        related_name="objectives"
    )
    target_date = models.DateField(null=True, blank=True)
    progress = models.PositiveIntegerField(default=0)


class HREvent(GRCBase):
    EVENT_TYPES = [
        ("arrival", "Arrival"),
        ("mobility", "Mobility"),
        ("departure", "Departure"),
    ]

    event_type = models.CharField(
        max_length=20,
        choices=EVENT_TYPES
    )
    event_date = models.DateField()
    access_revoked = models.BooleanField(default=False)
    equipment_returned = models.BooleanField(default=False)
    validated = models.BooleanField(default=False)


class TrainingPlan(GRCBase):
    year = models.PositiveIntegerField()
    budget = models.DecimalField(
        max_digits=14,
        decimal_places=2,
        default=0
    )


class TrainingSession(GRCBase):
    plan = models.ForeignKey(
        TrainingPlan,
        on_delete=models.CASCADE,
        related_name="sessions"
    )
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    completed = models.BooleanField(default=False)


class TrainingCertificate(GRCBase):
    session = models.ForeignKey(
        TrainingSession,
        on_delete=models.CASCADE,
        related_name="certificates"
    )
    holder = models.ForeignKey(
        "core.Actor",
        on_delete=models.PROTECT
    )
    issued_at = models.DateField()
    expires_at = models.DateField(null=True, blank=True)
