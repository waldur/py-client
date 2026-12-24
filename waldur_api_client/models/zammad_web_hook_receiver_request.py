from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.zammad_ticket_reference_request import ZammadTicketReferenceRequest


T = TypeVar("T", bound="ZammadWebHookReceiverRequest")


@_attrs_define
class ZammadWebHookReceiverRequest:
    """
    Attributes:
        ticket (ZammadTicketReferenceRequest):
    """

    ticket: "ZammadTicketReferenceRequest"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ticket = self.ticket.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ticket": ticket,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.zammad_ticket_reference_request import ZammadTicketReferenceRequest

        d = dict(src_dict)
        ticket = ZammadTicketReferenceRequest.from_dict(d.pop("ticket"))

        zammad_web_hook_receiver_request = cls(
            ticket=ticket,
        )

        zammad_web_hook_receiver_request.additional_properties = d
        return zammad_web_hook_receiver_request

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
