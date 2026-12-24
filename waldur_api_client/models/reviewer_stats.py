import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="ReviewerStats")


@_attrs_define
class ReviewerStats:
    """
    Attributes:
        total_reviews_completed (int): Reviews the reviewer submitted.
        total_reviews_declined (int): Assignments and reviews the reviewer declined.
        total_reviews_timeout (int): Assignments left unanswered until they expired, and reviews rejected at their
            deadline.
        average_review_time_days (Union[None, float]): Mean days from a review's creation to its submission.
        average_score_given (Union[None, float]): Mean overall score of the submitted reviews, in points. Null when they
            were scored on calls with different scales.
        average_score_given_max (Union[None, float]): The highest average_score_given could be; null when it is null.
        average_score_given_percent (Union[None, float]): Mean overall score of the submitted reviews, as a percentage
            of each review's call scale: 0 for the lowest score, 100 for the highest.
        last_review_date (Union[None, datetime.date]): When the reviewer last submitted a review.
    """

    total_reviews_completed: int
    total_reviews_declined: int
    total_reviews_timeout: int
    average_review_time_days: Union[None, float]
    average_score_given: Union[None, float]
    average_score_given_max: Union[None, float]
    average_score_given_percent: Union[None, float]
    last_review_date: Union[None, datetime.date]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_reviews_completed = self.total_reviews_completed

        total_reviews_declined = self.total_reviews_declined

        total_reviews_timeout = self.total_reviews_timeout

        average_review_time_days: Union[None, float]
        average_review_time_days = self.average_review_time_days

        average_score_given: Union[None, float]
        average_score_given = self.average_score_given

        average_score_given_max: Union[None, float]
        average_score_given_max = self.average_score_given_max

        average_score_given_percent: Union[None, float]
        average_score_given_percent = self.average_score_given_percent

        last_review_date: Union[None, str]
        if isinstance(self.last_review_date, datetime.date):
            last_review_date = self.last_review_date.isoformat()
        else:
            last_review_date = self.last_review_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "total_reviews_completed": total_reviews_completed,
                "total_reviews_declined": total_reviews_declined,
                "total_reviews_timeout": total_reviews_timeout,
                "average_review_time_days": average_review_time_days,
                "average_score_given": average_score_given,
                "average_score_given_max": average_score_given_max,
                "average_score_given_percent": average_score_given_percent,
                "last_review_date": last_review_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_reviews_completed = d.pop("total_reviews_completed")

        total_reviews_declined = d.pop("total_reviews_declined")

        total_reviews_timeout = d.pop("total_reviews_timeout")

        def _parse_average_review_time_days(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        average_review_time_days = _parse_average_review_time_days(d.pop("average_review_time_days"))

        def _parse_average_score_given(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        average_score_given = _parse_average_score_given(d.pop("average_score_given"))

        def _parse_average_score_given_max(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        average_score_given_max = _parse_average_score_given_max(d.pop("average_score_given_max"))

        def _parse_average_score_given_percent(data: object) -> Union[None, float]:
            if data is None:
                return data
            return cast(Union[None, float], data)

        average_score_given_percent = _parse_average_score_given_percent(d.pop("average_score_given_percent"))

        def _parse_last_review_date(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_review_date_type_0 = isoparse(data).date()

                return last_review_date_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        last_review_date = _parse_last_review_date(d.pop("last_review_date"))

        reviewer_stats = cls(
            total_reviews_completed=total_reviews_completed,
            total_reviews_declined=total_reviews_declined,
            total_reviews_timeout=total_reviews_timeout,
            average_review_time_days=average_review_time_days,
            average_score_given=average_score_given,
            average_score_given_max=average_score_given_max,
            average_score_given_percent=average_score_given_percent,
            last_review_date=last_review_date,
        )

        reviewer_stats.additional_properties = d
        return reviewer_stats

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
