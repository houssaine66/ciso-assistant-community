from datetime import date, timedelta
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from django.test import SimpleTestCase


class GRCDocumentDeadlineTests(SimpleTestCase):

    def test_registry(self):
        from notifications.registry import NOTIFICATION_REGISTRY

        entry = NOTIFICATION_REGISTRY["grc_document_review_due"]

        assert entry["mode"] == "condition"
        assert entry["channels"] == ["in_app"]
        assert entry["email_template"] is None

    def test_authorized_recipient(self):
        from notifications.tasks import grc_check_document_review_deadlines

        user = SimpleNamespace(pk="user-1")
        document = SimpleNamespace(
            pk="doc-1",
            name="Document fictif",
            next_review_date=date.today() + timedelta(days=15),
            reviewers=MagicMock(),
        )

        document.reviewers.all.return_value = []

        with (
            patch("doc_management.models.DocumentContainer.objects") as manager,
            patch("core.tasks._actor_emails", return_value={"test@example.invalid"}),
            patch("notifications.service._as_users", return_value=[user]),
            patch("doc_management.access.readable_ids", return_value={"doc-1"}),
            patch("notifications.service.notify_many", return_value=[]) as notify,
            patch("notifications.service.clear_stale") as clear,
        ):
            manager.filter.return_value.prefetch_related.return_value = [document]

            grc_check_document_review_deadlines.call_local()

            items = notify.call_args.args[1]

            assert len(items) == 1
            assert items[0][0] == [user]
            assert items[0][2]["days_remaining"] == 15
            assert clear.called

    def test_unauthorized_recipient(self):
        from notifications.tasks import grc_check_document_review_deadlines

        user = SimpleNamespace(pk="user-2")
        document = SimpleNamespace(
            pk="doc-2",
            name="Document confidentiel fictif",
            next_review_date=date.today() + timedelta(days=7),
            reviewers=MagicMock(),
        )

        document.reviewers.all.return_value = []

        with (
            patch("doc_management.models.DocumentContainer.objects") as manager,
            patch("core.tasks._actor_emails", return_value={"test@example.invalid"}),
            patch("notifications.service._as_users", return_value=[user]),
            patch("doc_management.access.readable_ids", return_value=set()),
            patch("notifications.service.notify_many", return_value=[]) as notify,
            patch("notifications.service.clear_stale") as clear,
        ):
            manager.filter.return_value.prefetch_related.return_value = [document]

            grc_check_document_review_deadlines.call_local()

            assert notify.call_args.args[1] == []
            assert clear.called
