from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceSwitchReleaseRequest")


@_attrs_define
class ResourceSwitchReleaseRequest:
    """
    Attributes:
        release_version (str): Version of the release to move the resource to.
        accepting_terms_of_service (Union[Unset, bool]): Records the caller's consent to the offering's active Terms of
            Service. Send true only when the user has seen and accepted them, never as a default of a client or integration:
            the action does not need it. Default: False.
        request_comment (Union[Unset, str]):
    """

    release_version: str
    accepting_terms_of_service: Union[Unset, bool] = False
    request_comment: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        release_version = self.release_version

        accepting_terms_of_service = self.accepting_terms_of_service

        request_comment = self.request_comment

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "release_version": release_version,
            }
        )
        if accepting_terms_of_service is not UNSET:
            field_dict["accepting_terms_of_service"] = accepting_terms_of_service
        if request_comment is not UNSET:
            field_dict["request_comment"] = request_comment

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        release_version = d.pop("release_version")

        accepting_terms_of_service = d.pop("accepting_terms_of_service", UNSET)

        request_comment = d.pop("request_comment", UNSET)

        resource_switch_release_request = cls(
            release_version=release_version,
            accepting_terms_of_service=accepting_terms_of_service,
            request_comment=request_comment,
        )

        resource_switch_release_request.additional_properties = d
        return resource_switch_release_request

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
