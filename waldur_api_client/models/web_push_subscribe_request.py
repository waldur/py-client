from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.web_push_keys_request import WebPushKeysRequest


T = TypeVar("T", bound="WebPushSubscribeRequest")


@_attrs_define
class WebPushSubscribeRequest:
    """
    Attributes:
        endpoint (str):
        keys (WebPushKeysRequest):
        user_agent (Union[Unset, str]):
    """

    endpoint: str
    keys: "WebPushKeysRequest"
    user_agent: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        endpoint = self.endpoint

        keys = self.keys.to_dict()

        user_agent = self.user_agent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "endpoint": endpoint,
                "keys": keys,
            }
        )
        if user_agent is not UNSET:
            field_dict["user_agent"] = user_agent

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.web_push_keys_request import WebPushKeysRequest

        d = dict(src_dict)
        endpoint = d.pop("endpoint")

        keys = WebPushKeysRequest.from_dict(d.pop("keys"))

        user_agent = d.pop("user_agent", UNSET)

        web_push_subscribe_request = cls(
            endpoint=endpoint,
            keys=keys,
            user_agent=user_agent,
        )

        web_push_subscribe_request.additional_properties = d
        return web_push_subscribe_request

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
