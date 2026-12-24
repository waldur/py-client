import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.non_working_period import NonWorkingPeriod


T = TypeVar("T", bound="CallManagingOrganisation")


@_attrs_define
class CallManagingOrganisation:
    """
    Attributes:
        url (str):
        uuid (UUID):
        created (datetime.datetime):
        customer (str):
        customer_name (str):
        customer_uuid (UUID):
        customer_image (str):
        customer_abbreviation (str):
        customer_native_name (str):
        customer_country (str):
        description (Union[Unset, str]):
        image (Union[None, Unset, str]):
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
        closures (Union[Unset, list['NonWorkingPeriod']]): Days the organization does not work besides weekends and
            public holidays.
        working_holidays (Union[Unset, list[datetime.date]]): Public holidays the organization works anyway.
        calendar_timezone (Union[Unset, str]): IANA timezone of the organization, e.g. Europe/Luxembourg. A deadline
            counted in working days is the end of the day there.
    """

    url: str
    uuid: UUID
    created: datetime.datetime
    customer: str
    customer_name: str
    customer_uuid: UUID
    customer_image: str
    customer_abbreviation: str
    customer_native_name: str
    customer_country: str
    description: Union[Unset, str] = UNSET
    image: Union[None, Unset, str] = UNSET
    max_active_proposals_per_applicant: Union[None, Unset, int] = UNSET
    count_working_days: Union[Unset, bool] = UNSET
    weekend_days: Union[Unset, list[int]] = UNSET
    holiday_country: Union[Unset, str] = UNSET
    holiday_subdivision: Union[Unset, str] = UNSET
    closures: Union[Unset, list["NonWorkingPeriod"]] = UNSET
    working_holidays: Union[Unset, list[datetime.date]] = UNSET
    calendar_timezone: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        created = self.created.isoformat()

        customer = self.customer

        customer_name = self.customer_name

        customer_uuid = str(self.customer_uuid)

        customer_image = self.customer_image

        customer_abbreviation = self.customer_abbreviation

        customer_native_name = self.customer_native_name

        customer_country = self.customer_country

        description = self.description

        image: Union[None, Unset, str]
        if isinstance(self.image, Unset):
            image = UNSET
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
                "url": url,
                "uuid": uuid,
                "created": created,
                "customer": customer,
                "customer_name": customer_name,
                "customer_uuid": customer_uuid,
                "customer_image": customer_image,
                "customer_abbreviation": customer_abbreviation,
                "customer_native_name": customer_native_name,
                "customer_country": customer_country,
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

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.non_working_period import NonWorkingPeriod

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        created = isoparse(d.pop("created"))

        customer = d.pop("customer")

        customer_name = d.pop("customer_name")

        customer_uuid = UUID(d.pop("customer_uuid"))

        customer_image = d.pop("customer_image")

        customer_abbreviation = d.pop("customer_abbreviation")

        customer_native_name = d.pop("customer_native_name")

        customer_country = d.pop("customer_country")

        description = d.pop("description", UNSET)

        def _parse_image(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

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
            closures_item = NonWorkingPeriod.from_dict(closures_item_data)

            closures.append(closures_item)

        working_holidays = []
        _working_holidays = d.pop("working_holidays", UNSET)
        for working_holidays_item_data in _working_holidays or []:
            working_holidays_item = isoparse(working_holidays_item_data).date()

            working_holidays.append(working_holidays_item)

        calendar_timezone = d.pop("calendar_timezone", UNSET)

        call_managing_organisation = cls(
            url=url,
            uuid=uuid,
            created=created,
            customer=customer,
            customer_name=customer_name,
            customer_uuid=customer_uuid,
            customer_image=customer_image,
            customer_abbreviation=customer_abbreviation,
            customer_native_name=customer_native_name,
            customer_country=customer_country,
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

        call_managing_organisation.additional_properties = d
        return call_managing_organisation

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
