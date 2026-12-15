from core.serializers import BaseModelSerializer
from .models import Committee, CommitteeMeeting, CommitteeDecision, StrategicAxis, StrategicObjective, HREvent, TrainingPlan, TrainingSession, TrainingCertificate

class CommitteeReadSerializer(BaseModelSerializer):
    class Meta:
        model = Committee
        fields = "__all__"

class CommitteeWriteSerializer(BaseModelSerializer):
    class Meta:
        model = Committee
        fields = "__all__"

class CommitteeMeetingReadSerializer(BaseModelSerializer):
    class Meta:
        model = CommitteeMeeting
        fields = "__all__"

class CommitteeMeetingWriteSerializer(BaseModelSerializer):
    class Meta:
        model = CommitteeMeeting
        fields = "__all__"

class CommitteeDecisionReadSerializer(BaseModelSerializer):
    class Meta:
        model = CommitteeDecision
        fields = "__all__"

class CommitteeDecisionWriteSerializer(BaseModelSerializer):
    class Meta:
        model = CommitteeDecision
        fields = "__all__"

class StrategicAxisReadSerializer(BaseModelSerializer):
    class Meta:
        model = StrategicAxis
        fields = "__all__"

class StrategicAxisWriteSerializer(BaseModelSerializer):
    class Meta:
        model = StrategicAxis
        fields = "__all__"

class StrategicObjectiveReadSerializer(BaseModelSerializer):
    class Meta:
        model = StrategicObjective
        fields = "__all__"

class StrategicObjectiveWriteSerializer(BaseModelSerializer):
    class Meta:
        model = StrategicObjective
        fields = "__all__"

class HREventReadSerializer(BaseModelSerializer):
    class Meta:
        model = HREvent
        fields = "__all__"

class HREventWriteSerializer(BaseModelSerializer):
    class Meta:
        model = HREvent
        fields = "__all__"

class TrainingPlanReadSerializer(BaseModelSerializer):
    class Meta:
        model = TrainingPlan
        fields = "__all__"

class TrainingPlanWriteSerializer(BaseModelSerializer):
    class Meta:
        model = TrainingPlan
        fields = "__all__"

class TrainingSessionReadSerializer(BaseModelSerializer):
    class Meta:
        model = TrainingSession
        fields = "__all__"

class TrainingSessionWriteSerializer(BaseModelSerializer):
    class Meta:
        model = TrainingSession
        fields = "__all__"

class TrainingCertificateReadSerializer(BaseModelSerializer):
    class Meta:
        model = TrainingCertificate
        fields = "__all__"

class TrainingCertificateWriteSerializer(BaseModelSerializer):
    class Meta:
        model = TrainingCertificate
        fields = "__all__"
