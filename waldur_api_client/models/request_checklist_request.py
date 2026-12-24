from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="RequestChecklistRequest")


@_attrs_define
class RequestChecklistRequest:
    """
    Attributes:
        request_checklist (Union[None, UUID]): A resource_request checklist asked on each resource request for the
            offering; null asks nothing.
    """

    request_checklist: Union[None, UUID]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        request_checklist: Union[None, str]
        if isinstance(self.request_checklist, UUID):
            request_checklist = str(self.request_checklist)
        else:
            request_checklist = self.request_checklist

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "request_checklist": request_checklist,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_request_checklist(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                request_checklist_type_0 = UUID(data)

                return request_checklist_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        request_checklist = _parse_request_checklist(d.pop("request_checklist"))

        request_checklist_request = cls(
            request_checklist=request_checklist,
        )

        request_checklist_request.additional_properties = d
        return request_checklist_request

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
