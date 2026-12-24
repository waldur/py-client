import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="PatchedExpertContractRequest")


@_attrs_define
class PatchedExpertContractRequest:
    """
    Attributes:
        call (Union[Unset, UUID]):
        round_ (Union[None, UUID, Unset]): The round it covers; null for every round of the call.
        user (Union[Unset, UUID]):
        expert_signed_on (Union[None, Unset, datetime.date]): When the expert signed the contract; empty while they have
            not.
        ju_signed_on (Union[None, Unset, datetime.date]): When the call's managing side signed the contract; empty while
            it has not.
        signed_on (Union[None, Unset, datetime.date]): When the contract was fully signed: the later of the two
            signatures, once both are recorded; empty while it is not.
        reference (Union[Unset, str]):
        notes (Union[Unset, str]):
    """

    call: Union[Unset, UUID] = UNSET
    round_: Union[None, UUID, Unset] = UNSET
    user: Union[Unset, UUID] = UNSET
    expert_signed_on: Union[None, Unset, datetime.date] = UNSET
    ju_signed_on: Union[None, Unset, datetime.date] = UNSET
    signed_on: Union[None, Unset, datetime.date] = UNSET
    reference: Union[Unset, str] = UNSET
    notes: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        call: Union[Unset, str] = UNSET
        if not isinstance(self.call, Unset):
            call = str(self.call)

        round_: Union[None, Unset, str]
        if isinstance(self.round_, Unset):
            round_ = UNSET
        elif isinstance(self.round_, UUID):
            round_ = str(self.round_)
        else:
            round_ = self.round_

        user: Union[Unset, str] = UNSET
        if not isinstance(self.user, Unset):
            user = str(self.user)

        expert_signed_on: Union[None, Unset, str]
        if isinstance(self.expert_signed_on, Unset):
            expert_signed_on = UNSET
        elif isinstance(self.expert_signed_on, datetime.date):
            expert_signed_on = self.expert_signed_on.isoformat()
        else:
            expert_signed_on = self.expert_signed_on

        ju_signed_on: Union[None, Unset, str]
        if isinstance(self.ju_signed_on, Unset):
            ju_signed_on = UNSET
        elif isinstance(self.ju_signed_on, datetime.date):
            ju_signed_on = self.ju_signed_on.isoformat()
        else:
            ju_signed_on = self.ju_signed_on

        signed_on: Union[None, Unset, str]
        if isinstance(self.signed_on, Unset):
            signed_on = UNSET
        elif isinstance(self.signed_on, datetime.date):
            signed_on = self.signed_on.isoformat()
        else:
            signed_on = self.signed_on

        reference = self.reference

        notes = self.notes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if call is not UNSET:
            field_dict["call"] = call
        if round_ is not UNSET:
            field_dict["round"] = round_
        if user is not UNSET:
            field_dict["user"] = user
        if expert_signed_on is not UNSET:
            field_dict["expert_signed_on"] = expert_signed_on
        if ju_signed_on is not UNSET:
            field_dict["ju_signed_on"] = ju_signed_on
        if signed_on is not UNSET:
            field_dict["signed_on"] = signed_on
        if reference is not UNSET:
            field_dict["reference"] = reference
        if notes is not UNSET:
            field_dict["notes"] = notes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _call = d.pop("call", UNSET)
        call: Union[Unset, UUID]
        if isinstance(_call, Unset):
            call = UNSET
        else:
            call = UUID(_call)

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

        _user = d.pop("user", UNSET)
        user: Union[Unset, UUID]
        if isinstance(_user, Unset):
            user = UNSET
        else:
            user = UUID(_user)

        def _parse_expert_signed_on(data: object) -> Union[None, Unset, datetime.date]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expert_signed_on_type_0 = isoparse(data).date()

                return expert_signed_on_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.date], data)

        expert_signed_on = _parse_expert_signed_on(d.pop("expert_signed_on", UNSET))

        def _parse_ju_signed_on(data: object) -> Union[None, Unset, datetime.date]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ju_signed_on_type_0 = isoparse(data).date()

                return ju_signed_on_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.date], data)

        ju_signed_on = _parse_ju_signed_on(d.pop("ju_signed_on", UNSET))

        def _parse_signed_on(data: object) -> Union[None, Unset, datetime.date]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_on_type_0 = isoparse(data).date()

                return signed_on_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.date], data)

        signed_on = _parse_signed_on(d.pop("signed_on", UNSET))

        reference = d.pop("reference", UNSET)

        notes = d.pop("notes", UNSET)

        patched_expert_contract_request = cls(
            call=call,
            round_=round_,
            user=user,
            expert_signed_on=expert_signed_on,
            ju_signed_on=ju_signed_on,
            signed_on=signed_on,
            reference=reference,
            notes=notes,
        )

        patched_expert_contract_request.additional_properties = d
        return patched_expert_contract_request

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
