from enum import Enum


class OfferStatus(str, Enum):
    SUBMITTED = "Submitted"
    UNDER_REVIEW = "UnderReview"
    ACCEPTED = "Accepted"
    DECLINED = "Declined"