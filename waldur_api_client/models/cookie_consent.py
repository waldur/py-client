import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="CookieConsent")


@_attrs_define
class CookieConsent:
    """
    Attributes:
        analytics (Union[None, Unset, bool]): Whether the person accepted analytics cookies; null until they decide.
        version (Union[Unset, str]): The cookie policy version the decision was given under. The portal asks again when
            the published version differs.
        modified (Union[None, Unset, datetime.datetime]): When the person last changed their decision.
    """

    analytics: Union[None, Unset, bool] = UNSET
    version: Union[Unset, str] = UNSET
    modified: Union[None, Unset, datetime.datetime] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        analytics: Union[None, Unset, bool]
        if isinstance(self.analytics, Unset):
            analytics = UNSET
        else:
            analytics = self.analytics

        version = self.version

        modified: Union[None, Unset, str]
        if isinstance(self.modified, Unset):
            modified = UNSET
        elif isinstance(self.modified, datetime.datetime):
            modified = self.modified.isoformat()
        else:
            modified = self.modified

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if analytics is not UNSET:
            field_dict["analytics"] = analytics
        if version is not UNSET:
            field_dict["version"] = version
        if modified is not UNSET:
            field_dict["modified"] = modified

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_analytics(data: object) -> Union[None, Unset, bool]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, bool], data)

        analytics = _parse_analytics(d.pop("analytics", UNSET))

        version = d.pop("version", UNSET)

        def _parse_modified(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                modified_type_0 = isoparse(data)

                return modified_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        modified = _parse_modified(d.pop("modified", UNSET))

        cookie_consent = cls(
            analytics=analytics,
            version=version,
            modified=modified,
        )

        cookie_consent.additional_properties = d
        return cookie_consent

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
