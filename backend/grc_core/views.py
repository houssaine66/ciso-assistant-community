from core.views import BaseModelViewSet
from . import models

class CommitteeViewSet(BaseModelViewSet):
    model = models.Committee
    serializers_module = "grc_core.serializers"
    filterset_fields = ["folder"]
    search_fields = ["name", "description"]

class CommitteeMeetingViewSet(BaseModelViewSet):
    model = models.CommitteeMeeting
    serializers_module = "grc_core.serializers"
    filterset_fields = ["folder"]
    search_fields = ["name", "description"]

class CommitteeDecisionViewSet(BaseModelViewSet):
    model = models.CommitteeDecision
    serializers_module = "grc_core.serializers"
    filterset_fields = ["folder"]
    search_fields = ["name", "description"]

class StrategicAxisViewSet(BaseModelViewSet):
    model = models.StrategicAxis
    serializers_module = "grc_core.serializers"
    filterset_fields = ["folder"]
    search_fields = ["name", "description"]

class StrategicObjectiveViewSet(BaseModelViewSet):
    model = models.StrategicObjective
    serializers_module = "grc_core.serializers"
    filterset_fields = ["folder"]
    search_fields = ["name", "description"]

class HREventViewSet(BaseModelViewSet):
    model = models.HREvent
    serializers_module = "grc_core.serializers"
    filterset_fields = ["folder"]
    search_fields = ["name", "description"]

class TrainingPlanViewSet(BaseModelViewSet):
    model = models.TrainingPlan
    serializers_module = "grc_core.serializers"
    filterset_fields = ["folder"]
    search_fields = ["name", "description"]

class TrainingSessionViewSet(BaseModelViewSet):
    model = models.TrainingSession
    serializers_module = "grc_core.serializers"
    filterset_fields = ["folder"]
    search_fields = ["name", "description"]

class TrainingCertificateViewSet(BaseModelViewSet):
    model = models.TrainingCertificate
    serializers_module = "grc_core.serializers"
    filterset_fields = ["folder"]
    search_fields = ["name", "description"]
