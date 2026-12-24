from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.micro_app_mode_enum import MicroAppModeEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.patched_micro_app_setting_request_config import PatchedMicroAppSettingRequestConfig


T = TypeVar("T", bound="PatchedMicroAppSettingRequest")


@_attrs_define
class PatchedMicroAppSettingRequest:
    """
    Attributes:
        name (Union[Unset, str]): The app's directory under apps/ and its path under the portal.
        mode (Union[Unset, MicroAppModeEnum]):
        config (Union[Unset, PatchedMicroAppSettingRequestConfig]): Values for the settings the app declares, such as
            the offerings it works with. A setting left out takes the app's default. The app's users can read these values,
            so they must not hold secrets.
        feedback_enabled (Union[Unset, bool]): Whether the app offers its users the feedback launcher, when an open
            feedback collector targets them.
    """

    name: Union[Unset, str] = UNSET
    mode: Union[Unset, MicroAppModeEnum] = UNSET
    config: Union[Unset, "PatchedMicroAppSettingRequestConfig"] = UNSET
    feedback_enabled: Union[Unset, bool] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        mode: Union[Unset, str] = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        config: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()

        feedback_enabled = self.feedback_enabled

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if mode is not UNSET:
            field_dict["mode"] = mode
        if config is not UNSET:
            field_dict["config"] = config
        if feedback_enabled is not UNSET:
            field_dict["feedback_enabled"] = feedback_enabled

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.patched_micro_app_setting_request_config import PatchedMicroAppSettingRequestConfig

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: Union[Unset, MicroAppModeEnum]
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = MicroAppModeEnum(_mode)

        _config = d.pop("config", UNSET)
        config: Union[Unset, PatchedMicroAppSettingRequestConfig]
        if isinstance(_config, Unset):
            config = UNSET
        else:
            config = PatchedMicroAppSettingRequestConfig.from_dict(_config)

        feedback_enabled = d.pop("feedback_enabled", UNSET)

        patched_micro_app_setting_request = cls(
            name=name,
            mode=mode,
            config=config,
            feedback_enabled=feedback_enabled,
        )

        patched_micro_app_setting_request.additional_properties = d
        return patched_micro_app_setting_request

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
