from django.urls import include, path
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register("committees", views.CommitteeViewSet, basename="committees")
router.register("committee-meetings", views.CommitteeMeetingViewSet, basename="committee-meetings")
router.register("committee-decisions", views.CommitteeDecisionViewSet, basename="committee-decisions")
router.register("strategic-axes", views.StrategicAxisViewSet, basename="strategic-axes")
router.register("strategic-objectives", views.StrategicObjectiveViewSet, basename="strategic-objectives")
router.register("hr-events", views.HREventViewSet, basename="hr-events")
router.register("training-plans", views.TrainingPlanViewSet, basename="training-plans")
router.register("training-sessions", views.TrainingSessionViewSet, basename="training-sessions")
router.register("training-certificates", views.TrainingCertificateViewSet, basename="training-certificates")

urlpatterns = [
    path("", include(router.urls)),
]
