from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ScienceDomainPresetConflict")


@_attrs_define
class ScienceDomainPresetConflict:
    """
    Attributes:
        code (str):
        existing_name (str): Name of the domain or sub-domain that already holds the code, the first by name if several
            do.
        existing_domain_code (Union[None, str]): Code of the domain the existing sub-domain is under. Null when the
            conflict is about a domain.
        existing_domain_name (Union[None, str]): Name of the domain the existing sub-domain is under. Null when the
            conflict is about a domain.
        preset_name (str): Name the preset gives to the domain or sub-domain with this code.
    """

    code: str
    existing_name: str
    existing_domain_code: Union[None, str]
    existing_domain_name: Union[None, str]
    preset_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        existing_name = self.existing_name

        existing_domain_code: Union[None, str]
        existing_domain_code = self.existing_domain_code

        existing_domain_name: Union[None, str]
        existing_domain_name = self.existing_domain_name

        preset_name = self.preset_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "existing_name": existing_name,
                "existing_domain_code": existing_domain_code,
                "existing_domain_name": existing_domain_name,
                "preset_name": preset_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code")

        existing_name = d.pop("existing_name")

        def _parse_existing_domain_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        existing_domain_code = _parse_existing_domain_code(d.pop("existing_domain_code"))

        def _parse_existing_domain_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        existing_domain_name = _parse_existing_domain_name(d.pop("existing_domain_name"))

        preset_name = d.pop("preset_name")

        science_domain_preset_conflict = cls(
            code=code,
            existing_name=existing_name,
            existing_domain_code=existing_domain_code,
            existing_domain_name=existing_domain_name,
            preset_name=preset_name,
        )

        science_domain_preset_conflict.additional_properties = d
        return science_domain_preset_conflict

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
