from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="EmailInvitationRequest")


@_attrs_define
class EmailInvitationRequest:
    """
    Attributes:
        email (str): Email address to send the invitation to
        round_ (Union[None, UUID, Unset]): The round the reviewers are invited for, on a call whose team is per round.
            Left out on a call whose team is the same for every round.
        invitation_message (Union[Unset, str]): Custom message to include in invitation email
        max_assignments (Union[Unset, int]):  Default: 5.
    """

    email: str
    round_: Union[None, UUID, Unset] = UNSET
    invitation_message: Union[Unset, str] = UNSET
    max_assignments: Union[Unset, int] = 5
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        round_: Union[None, Unset, str]
        if isinstance(self.round_, Unset):
            round_ = UNSET
        elif isinstance(self.round_, UUID):
            round_ = str(self.round_)
        else:
            round_ = self.round_

        invitation_message = self.invitation_message

        max_assignments = self.max_assignments

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
            }
        )
        if round_ is not UNSET:
            field_dict["round"] = round_
        if invitation_message is not UNSET:
            field_dict["invitation_message"] = invitation_message
        if max_assignments is not UNSET:
            field_dict["max_assignments"] = max_assignments

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        def _parse_round_(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                round_type_0 = UUID(data)

                return round_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        round_ = _parse_round_(d.pop("round", UNSET))

        invitation_message = d.pop("invitation_message", UNSET)

        max_assignments = d.pop("max_assignments", UNSET)

        email_invitation_request = cls(
            email=email,
            round_=round_,
            invitation_message=invitation_message,
            max_assignments=max_assignments,
        )

        email_invitation_request.additional_properties = d
        return email_invitation_request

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
