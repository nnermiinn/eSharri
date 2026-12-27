import unittest
from contextlib import nullcontext

from backend.application.offers.offer_service import OfferService
from backend.domain.offers.offer_domain import OfferDomain
from backend.domain.offers.offer_status import OfferStatus
from backend.domain.users.local_provider import LocalProvider


class FakeOfferRepository:

    def __init__(self):
        self.offers = []

    def save(self, offer):
        if offer.offer_id is None:
            offer.offer_id = len(self.offers) + 1
            self.offers.append(offer)

        return offer.offer_id


class FakePublishedReportService:

    def lock_published_for_offer(self, report_id):
        if report_id != 1:
            raise ValueError("Raportimi nuk është publikuar.")

        return report_id


class FakeTransaction:

    def atomic(self):
        return nullcontext()


class TestOfferService(unittest.TestCase):

    def setUp(self):

        self.repository = FakeOfferRepository()

        self.service = OfferService(
            OfferDomain(self.repository),
            FakePublishedReportService(),
            FakeTransaction()
        )

        self.provider = LocalProvider(
            user_id=1,
            full_name="Test Provider",
            email="test@example.com",
            company_name="Test Company",
            service_type="Transport",
            phone_number="049123456"
        )

    def test_submit_offer(self):

        offer_id = self.service.submit_offer(
            self.provider, 1, "Ofroj ndihme"
        )

        self.assertEqual(offer_id, 1)

        self.assertEqual(
            self.repository.offers[0].status,
            OfferStatus.SUBMITTED
        )

    def test_unpublished_report(self):

        with self.assertRaises(ValueError):
            self.service.submit_offer(
                self.provider, 2, "Ofroj ndihme"
            )

        self.assertEqual(len(self.repository.offers), 0)

    def test_unauthorized_provider(self):

        with self.assertRaises(PermissionError):
            self.service.submit_offer(
                object(), 1, "Ofroj ndihme"
            )