from collections.abc import Mapping as _Mapping
from io import BytesIO
from typing import Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, Unset

T = TypeVar("T", bound="OrderConsumerInfoRequestMultipart")


@_attrs_define
class OrderConsumerInfoRequestMultipart:
    """
    Attributes:
        consumer_message (Union[Unset, str]):
        consumer_message_attachment (Union[File, None, Unset]):
    """

    consumer_message: Union[Unset, str] = UNSET
    consumer_message_attachment: Union[File, None, Unset] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        consumer_message = self.consumer_message

        consumer_message_attachment: Union[None, Unset, types.FileTypes]
        if isinstance(self.consumer_message_attachment, Unset):
            consumer_message_attachment = UNSET
        elif isinstance(self.consumer_message_attachment, File):
            consumer_message_attachment = self.consumer_message_attachment.to_tuple()

        else:
            consumer_message_attachment = self.consumer_message_attachment

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if consumer_message is not UNSET:
            field_dict["consumer_message"] = consumer_message
        if consumer_message_attachment is not UNSET:
            field_dict["consumer_message_attachment"] = consumer_message_attachment

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        if not isinstance(self.consumer_message, Unset):
            files.append(("consumer_message", (None, str(self.consumer_message).encode(), "text/plain")))

        if not isinstance(self.consumer_message_attachment, Unset):
            if isinstance(self.consumer_message_attachment, File):
                files.append(("consumer_message_attachment", self.consumer_message_attachment.to_tuple()))
            else:
                files.append(
                    (
                        "consumer_message_attachment",
                        (None, str(self.consumer_message_attachment).encode(), "text/plain"),
                    )
                )

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        consumer_message = d.pop("consumer_message", UNSET)

        def _parse_consumer_message_attachment(data: object) -> Union[File, None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, bytes):
                    raise TypeError()
                consumer_message_attachment_type_0 = File(payload=BytesIO(data))

                return consumer_message_attachment_type_0
            except:  # noqa: E722
                pass
            return cast(Union[File, None, Unset], data)

        consumer_message_attachment = _parse_consumer_message_attachment(d.pop("consumer_message_attachment", UNSET))

        order_consumer_info_request_multipart = cls(
            consumer_message=consumer_message,
            consumer_message_attachment=consumer_message_attachment,
        )

        order_consumer_info_request_multipart.additional_properties = d
        return order_consumer_info_request_multipart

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
