import datetime
import json
from collections.abc import Mapping as _Mapping
from io import BytesIO
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from .. import types
from ..types import UNSET, File, Unset

if TYPE_CHECKING:
    from ..models.non_working_period_request import NonWorkingPeriodRequest


T = TypeVar("T", bound="CallManagingOrganisationRequestMultipart")


@_attrs_define
class CallManagingOrganisationRequestMultipart:
    """
    Attributes:
        customer (str):
        description (Union[Unset, str]):
        image (Union[File, None, Unset]):
        max_active_proposals_per_applicant (Union[None, Unset, int]): How many proposals an applicant may have under
            evaluation or running as a project, across all of this organization's calls, before they may submit another.
            Empty sets no limit.
        count_working_days (Union[Unset, bool]): Count step durations in working days, skipping weekends, public
            holidays and closures, and end deadlines at the end of a working day. Off: durations are calendar days from the
            exact start.
        weekend_days (Union[Unset, list[int]]): Weekdays not worked, 0 (Monday) to 6 (Sunday).
        holiday_country (Union[Unset, str]): Country (ISO 3166-1 alpha-2) whose public holidays are not worked. Empty:
            no public holidays.
        holiday_subdivision (Union[Unset, str]): Region of the country whose own public holidays count too.
        closures (Union[Unset, list['NonWorkingPeriodRequest']]): Days the organization does not work besides weekends
            and public holidays.
        working_holidays (Union[Unset, list[datetime.date]]): Public holidays the organization works anyway.
        calendar_timezone (Union[Unset, str]): IANA timezone of the organization, e.g. Europe/Luxembourg. A deadline
            counted in working days is the end of the day there.
    """

    customer: str
    description: Union[Unset, str] = UNSET
    image: Union[File, None, Unset] = UNSET
    max_active_proposals_per_applicant: Union[None, Unset, int] = UNSET
    count_working_days: Union[Unset, bool] = UNSET
    weekend_days: Union[Unset, list[int]] = UNSET
    holiday_country: Union[Unset, str] = UNSET
    holiday_subdivision: Union[Unset, str] = UNSET
    closures: Union[Unset, list["NonWorkingPeriodRequest"]] = UNSET
    working_holidays: Union[Unset, list[datetime.date]] = UNSET
    calendar_timezone: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        customer = self.customer

        description = self.description

        image: Union[None, Unset, types.FileTypes]
        if isinstance(self.image, Unset):
            image = UNSET
        elif isinstance(self.image, File):
            image = self.image.to_tuple()

        else:
            image = self.image

        max_active_proposals_per_applicant: Union[None, Unset, int]
        if isinstance(self.max_active_proposals_per_applicant, Unset):
            max_active_proposals_per_applicant = UNSET
        else:
            max_active_proposals_per_applicant = self.max_active_proposals_per_applicant

        count_working_days = self.count_working_days

        weekend_days: Union[Unset, list[int]] = UNSET
        if not isinstance(self.weekend_days, Unset):
            weekend_days = self.weekend_days

        holiday_country = self.holiday_country

        holiday_subdivision = self.holiday_subdivision

        closures: Union[Unset, list[dict[str, Any]]] = UNSET
        if not isinstance(self.closures, Unset):
            closures = []
            for closures_item_data in self.closures:
                closures_item = closures_item_data.to_dict()
                closures.append(closures_item)

        working_holidays: Union[Unset, list[str]] = UNSET
        if not isinstance(self.working_holidays, Unset):
            working_holidays = []
            for working_holidays_item_data in self.working_holidays:
                working_holidays_item = working_holidays_item_data.isoformat()
                working_holidays.append(working_holidays_item)

        calendar_timezone = self.calendar_timezone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "customer": customer,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if image is not UNSET:
            field_dict["image"] = image
        if max_active_proposals_per_applicant is not UNSET:
            field_dict["max_active_proposals_per_applicant"] = max_active_proposals_per_applicant
        if count_working_days is not UNSET:
            field_dict["count_working_days"] = count_working_days
        if weekend_days is not UNSET:
            field_dict["weekend_days"] = weekend_days
        if holiday_country is not UNSET:
            field_dict["holiday_country"] = holiday_country
        if holiday_subdivision is not UNSET:
            field_dict["holiday_subdivision"] = holiday_subdivision
        if closures is not UNSET:
            field_dict["closures"] = closures
        if working_holidays is not UNSET:
            field_dict["working_holidays"] = working_holidays
        if calendar_timezone is not UNSET:
            field_dict["calendar_timezone"] = calendar_timezone

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("customer", (None, str(self.customer).encode(), "text/plain")))

        if not isinstance(self.description, Unset):
            files.append(("description", (None, str(self.description).encode(), "text/plain")))

        if not isinstance(self.image, Unset):
            if isinstance(self.image, File):
                files.append(("image", self.image.to_tuple()))
            else:
                files.append(("image", (None, str(self.image).encode(), "text/plain")))

        if not isinstance(self.max_active_proposals_per_applicant, Unset):
            if isinstance(self.max_active_proposals_per_applicant, int):
                files.append(
                    (
                        "max_active_proposals_per_applicant",
                        (None, str(self.max_active_proposals_per_applicant).encode(), "text/plain"),
                    )
                )
            else:
                files.append(
                    (
                        "max_active_proposals_per_applicant",
                        (None, str(self.max_active_proposals_per_applicant).encode(), "text/plain"),
                    )
                )

        if not isinstance(self.count_working_days, Unset):
            files.append(("count_working_days", (None, str(self.count_working_days).encode(), "text/plain")))

        if not isinstance(self.weekend_days, Unset):
            for weekend_days_item_element in self.weekend_days:
                files.append(("weekend_days", (None, str(weekend_days_item_element).encode(), "text/plain")))

        if not isinstance(self.holiday_country, Unset):
            files.append(("holiday_country", (None, str(self.holiday_country).encode(), "text/plain")))

        if not isinstance(self.holiday_subdivision, Unset):
            files.append(("holiday_subdivision", (None, str(self.holiday_subdivision).encode(), "text/plain")))

        if not isinstance(self.closures, Unset):
            for closures_item_element in self.closures:
                files.append(
                    ("closures", (None, json.dumps(closures_item_element.to_dict()).encode(), "application/json"))
                )

        if not isinstance(self.working_holidays, Unset):
            for working_holidays_item_element in self.working_holidays:
                files.append(
                    ("working_holidays", (None, working_holidays_item_element.isoformat().encode(), "text/plain"))
                )

        if not isinstance(self.calendar_timezone, Unset):
            files.append(("calendar_timezone", (None, str(self.calendar_timezone).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.non_working_period_request import NonWorkingPeriodRequest

        d = dict(src_dict)
        customer = d.pop("customer")

        description = d.pop("description", UNSET)

        def _parse_image(data: object) -> Union[File, None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, bytes):
                    raise TypeError()
                image_type_0 = File(payload=BytesIO(data))

                return image_type_0
            except:  # noqa: E722
                pass
            return cast(Union[File, None, Unset], data)

        image = _parse_image(d.pop("image", UNSET))

        def _parse_max_active_proposals_per_applicant(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        max_active_proposals_per_applicant = _parse_max_active_proposals_per_applicant(
            d.pop("max_active_proposals_per_applicant", UNSET)
        )

        count_working_days = d.pop("count_working_days", UNSET)

        weekend_days = cast(list[int], d.pop("weekend_days", UNSET))

        holiday_country = d.pop("holiday_country", UNSET)

        holiday_subdivision = d.pop("holiday_subdivision", UNSET)

        closures = []
        _closures = d.pop("closures", UNSET)
        for closures_item_data in _closures or []:
            closures_item = NonWorkingPeriodRequest.from_dict(closures_item_data)

            closures.append(closures_item)

        working_holidays = []
        _working_holidays = d.pop("working_holidays", UNSET)
        for working_holidays_item_data in _working_holidays or []:
            working_holidays_item = isoparse(working_holidays_item_data).date()

            working_holidays.append(working_holidays_item)

        calendar_timezone = d.pop("calendar_timezone", UNSET)

        call_managing_organisation_request_multipart = cls(
            customer=customer,
            description=description,
            image=image,
            max_active_proposals_per_applicant=max_active_proposals_per_applicant,
            count_working_days=count_working_days,
            weekend_days=weekend_days,
            holiday_country=holiday_country,
            holiday_subdivision=holiday_subdivision,
            closures=closures,
            working_holidays=working_holidays,
            calendar_timezone=calendar_timezone,
        )

        call_managing_organisation_request_multipart.additional_properties = d
        return call_managing_organisation_request_multipart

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
