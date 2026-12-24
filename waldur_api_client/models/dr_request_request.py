from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.operation_enum import OperationEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="DRRequestRequest")


@_attrs_define
class DRRequestRequest:
    """
    Attributes:
        operation (OperationEnum):
        revision (Union[Unset, str]): validate and recover: the package revision; the newest complete one by default.
        profile (Union[Unset, UUID]): recover: the target profile, one of the DR policy's; its first by default.
    """

    operation: OperationEnum
    revision: Union[Unset, str] = UNSET
    profile: Union[Unset, UUID] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        operation = self.operation.value

        revision = self.revision

        profile: Union[Unset, str] = UNSET
        if not isinstance(self.profile, Unset):
            profile = str(self.profile)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "operation": operation,
            }
        )
        if revision is not UNSET:
            field_dict["revision"] = revision
        if profile is not UNSET:
            field_dict["profile"] = profile

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        operation = OperationEnum(d.pop("operation"))

        revision = d.pop("revision", UNSET)

        _profile = d.pop("profile", UNSET)
        profile: Union[Unset, UUID]
        if isinstance(_profile, Unset):
            profile = UNSET
        else:
            profile = UUID(_profile)

        dr_request_request = cls(
            operation=operation,
            revision=revision,
            profile=profile,
        )

        dr_request_request.additional_properties = d
        return dr_request_request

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
