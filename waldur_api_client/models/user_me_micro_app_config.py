from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.user_me_micro_app_config_additional_property import UserMeMicroAppConfigAdditionalProperty


T = TypeVar("T", bound="UserMeMicroAppConfig")


@_attrs_define
class UserMeMicroAppConfig:
    """The operator's values for the settings of each micro-app this user may open, by app; a setting left out takes the
    app's default.

    """

    additional_properties: dict[str, "UserMeMicroAppConfigAdditionalProperty"] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.user_me_micro_app_config_additional_property import UserMeMicroAppConfigAdditionalProperty

        d = dict(src_dict)
        user_me_micro_app_config = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = UserMeMicroAppConfigAdditionalProperty.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        user_me_micro_app_config.additional_properties = additional_properties
        return user_me_micro_app_config

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> "UserMeMicroAppConfigAdditionalProperty":
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: "UserMeMicroAppConfigAdditionalProperty") -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
