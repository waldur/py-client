import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.estimate_change_request import EstimateChangeRequest


T = TypeVar("T", bound="EstimateRequestRequest")


@_attrs_define
class EstimateRequestRequest:
    """
    Attributes:
        changes (list['EstimateChangeRequest']):
        month (Union[None, Unset, datetime.date]): First day of the reference month, not before the current one;
            defaults to next month.
    """

    changes: list["EstimateChangeRequest"]
    month: Union[None, Unset, datetime.date] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changes = []
        for changes_item_data in self.changes:
            changes_item = changes_item_data.to_dict()
            changes.append(changes_item)

        month: Union[None, Unset, str]
        if isinstance(self.month, Unset):
            month = UNSET
        elif isinstance(self.month, datetime.date):
            month = self.month.isoformat()
        else:
            month = self.month

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "changes": changes,
            }
        )
        if month is not UNSET:
            field_dict["month"] = month

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.estimate_change_request import EstimateChangeRequest

        d = dict(src_dict)
        changes = []
        _changes = d.pop("changes")
        for changes_item_data in _changes:
            changes_item = EstimateChangeRequest.from_dict(changes_item_data)

            changes.append(changes_item)

        def _parse_month(data: object) -> Union[None, Unset, datetime.date]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                month_type_0 = isoparse(data).date()

                return month_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.date], data)

        month = _parse_month(d.pop("month", UNSET))

        estimate_request_request = cls(
            changes=changes,
            month=month,
        )

        estimate_request_request.additional_properties = d
        return estimate_request_request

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
