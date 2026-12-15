from datetime import timedelta

from django.test import TestCase
from django.utils import timezone

from accounts.models import User
from events.models import Event
from events.selectors import get_public_upcoming_events


class PublicUpcomingEventsSelectorTests(TestCase):

    def setUp(self):
        self.organizer = User.objects.create_user(
            username="organizer_test",
            password="TestPass123!",
            role=User.Role.ORGANIZER,
        )

        now = timezone.now()

        self.workshop = Event.objects.create(
            organizer=self.organizer,
            title="Python Workshop",
            description="Learn Python programming.",
            category=Event.Category.WORKSHOP,
            start_datetime=now + timedelta(days=5),
            end_datetime=now + timedelta(days=5, hours=2),
            venue="Engineering Faculty",
            capacity=30,
        )

        self.seminar = Event.objects.create(
            organizer=self.organizer,
            title="Cloud Computing Seminar",
            description="Introduction to cloud computing.",
            category=Event.Category.SEMINAR,
            start_datetime=now + timedelta(days=7),
            end_datetime=now + timedelta(days=7, hours=2),
            venue="Main Hall",
            capacity=50,
        )

        self.past_event = Event.objects.create(
            organizer=self.organizer,
            title="Past Workshop",
            description="An old event.",
            category=Event.Category.WORKSHOP,
            start_datetime=now - timedelta(days=5),
            end_datetime=now - timedelta(days=5) + timedelta(hours=2),
            venue="Old Hall",
            capacity=20,
        )

        self.cancelled_event = Event.objects.create(
            organizer=self.organizer,
            title="Cancelled Seminar",
            description="This event was cancelled.",
            category=Event.Category.SEMINAR,
            start_datetime=now + timedelta(days=10),
            end_datetime=now + timedelta(days=10, hours=2),
            venue="Conference Room",
            capacity=40,
            status=Event.Status.CANCELLED,
        )

    def test_returns_only_active_upcoming_events(self):
        events = get_public_upcoming_events()

        self.assertEqual(
            list(events),
            [self.workshop, self.seminar],
        )

    def test_excludes_past_events(self):
        events = get_public_upcoming_events()

        self.assertNotIn(self.past_event, events)

    def test_excludes_cancelled_events(self):
        events = get_public_upcoming_events()

        self.assertNotIn(self.cancelled_event, events)

    def test_searches_events_by_title(self):
        events = get_public_upcoming_events(search_query="python")

        self.assertEqual(
            list(events),
            [self.workshop],
        )

    def test_filters_events_by_category(self):
        events = get_public_upcoming_events(category=Event.Category.SEMINAR)

        self.assertEqual(
            list(events),
            [self.seminar],
        )
