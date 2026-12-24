from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SetProjectShortnameRequest")


@_attrs_define
class SetProjectShortnameRequest:
    """
    Attributes:
        shortname (str): A short, unique name for the project. It will be used to form the local username of any users
            in the project on any systems. Should only contain lower-case letters and digits and must start with a letter.
    """

    shortname: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shortname = self.shortname

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "shortname": shortname,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shortname = d.pop("shortname")

        set_project_shortname_request = cls(
            shortname=shortname,
        )

        set_project_shortname_request.additional_properties = d
        return set_project_shortname_request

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
