from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.eligibility_reason_code_enum import EligibilityReasonCodeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="EligibilityReason")


@_attrs_define
class EligibilityReason:
    """
    Attributes:
        code (EligibilityReasonCodeEnum):
        message (str):
        limit (Union[Unset, int]): applicant_capacity only: how many places an applicant may hold.
        held (Union[Unset, int]): applicant_capacity only: how many places the caller holds.
    """

    code: EligibilityReasonCodeEnum
    message: str
    limit: Union[Unset, int] = UNSET
    held: Union[Unset, int] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        message = self.message

        limit = self.limit

        held = self.held

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "message": message,
            }
        )
        if limit is not UNSET:
            field_dict["limit"] = limit
        if held is not UNSET:
            field_dict["held"] = held

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = EligibilityReasonCodeEnum(d.pop("code"))

        message = d.pop("message")

        limit = d.pop("limit", UNSET)

        held = d.pop("held", UNSET)

        eligibility_reason = cls(
            code=code,
            message=message,
            limit=limit,
            held=held,
        )

        eligibility_reason.additional_properties = d
        return eligibility_reason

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
