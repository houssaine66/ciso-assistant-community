from django.test import SimpleTestCase
from django.apps import apps

from core.permissions import RBACPermissions
from grc_core import views


class GRCCoreSecurityTests(SimpleTestCase):

    def test_nine_models_registered(self):
        models = list(apps.get_app_config("grc_core").get_models())
        self.assertEqual(len(models), 9)

    def test_viewsets_use_rbac(self):
        viewsets = [
            views.CommitteeViewSet,
            views.CommitteeMeetingViewSet,
            views.CommitteeDecisionViewSet,
            views.StrategicAxisViewSet,
            views.StrategicObjectiveViewSet,
            views.HREventViewSet,
            views.TrainingPlanViewSet,
            views.TrainingSessionViewSet,
            views.TrainingCertificateViewSet,
        ]

        self.assertEqual(len(viewsets), 9)

        for viewset in viewsets:
            permissions = viewset().get_permissions()

            self.assertTrue(
                any(isinstance(p, RBACPermissions) for p in permissions),
                f"RBAC missing for {viewset.__name__}",
            )
