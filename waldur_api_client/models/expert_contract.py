import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="ExpertContract")


@_attrs_define
class ExpertContract:
    """
    Attributes:
        uuid (UUID):
        call (UUID):
        call_name (str):
        call_requires_contract (bool): The call grants its expert roles only under a signed contract; otherwise the
            contract is on record and nothing waits for it.
        round_name (Union[None, str]):
        user (UUID):
        user_full_name (str):
        user_email (str):
        is_signed (bool):
        has_access (bool): The expert holds a panel member's or a reviewer's role where the contract covers.
        created_by_full_name (Union[None, str]):
        created (datetime.datetime):
        modified (datetime.datetime):
        round_ (Union[None, UUID, Unset]): The round it covers; null for every round of the call.
        expert_signed_on (Union[None, Unset, datetime.date]): When the expert signed the contract; empty while they have
            not.
        ju_signed_on (Union[None, Unset, datetime.date]): When the call's managing side signed the contract; empty while
            it has not.
        signed_on (Union[None, Unset, datetime.date]): When the contract was fully signed: the later of the two
            signatures, once both are recorded; empty while it is not.
        reference (Union[Unset, str]):
        notes (Union[Unset, str]):
    """

    uuid: UUID
    call: UUID
    call_name: str
    call_requires_contract: bool
    round_name: Union[None, str]
    user: UUID
    user_full_name: str
    user_email: str
    is_signed: bool
    has_access: bool
    created_by_full_name: Union[None, str]
    created: datetime.datetime
    modified: datetime.datetime
    round_: Union[None, UUID, Unset] = UNSET
    expert_signed_on: Union[None, Unset, datetime.date] = UNSET
    ju_signed_on: Union[None, Unset, datetime.date] = UNSET
    signed_on: Union[None, Unset, datetime.date] = UNSET
    reference: Union[Unset, str] = UNSET
    notes: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        uuid = str(self.uuid)

        call = str(self.call)

        call_name = self.call_name

        call_requires_contract = self.call_requires_contract

        round_name: Union[None, str]
        round_name = self.round_name

        user = str(self.user)

        user_full_name = self.user_full_name

        user_email = self.user_email

        is_signed = self.is_signed

        has_access = self.has_access

        created_by_full_name: Union[None, str]
        created_by_full_name = self.created_by_full_name

        created = self.created.isoformat()

        modified = self.modified.isoformat()

        round_: Union[None, Unset, str]
        if isinstance(self.round_, Unset):
            round_ = UNSET
        elif isinstance(self.round_, UUID):
            round_ = str(self.round_)
        else:
            round_ = self.round_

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
        field_dict.update(
            {
                "uuid": uuid,
                "call": call,
                "call_name": call_name,
                "call_requires_contract": call_requires_contract,
                "round_name": round_name,
                "user": user,
                "user_full_name": user_full_name,
                "user_email": user_email,
                "is_signed": is_signed,
                "has_access": has_access,
                "created_by_full_name": created_by_full_name,
                "created": created,
                "modified": modified,
            }
        )
        if round_ is not UNSET:
            field_dict["round"] = round_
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
        uuid = UUID(d.pop("uuid"))

        call = UUID(d.pop("call"))

        call_name = d.pop("call_name")

        call_requires_contract = d.pop("call_requires_contract")

        def _parse_round_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        round_name = _parse_round_name(d.pop("round_name"))

        user = UUID(d.pop("user"))

        user_full_name = d.pop("user_full_name")

        user_email = d.pop("user_email")

        is_signed = d.pop("is_signed")

        has_access = d.pop("has_access")

        def _parse_created_by_full_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        created_by_full_name = _parse_created_by_full_name(d.pop("created_by_full_name"))

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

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

        expert_contract = cls(
            uuid=uuid,
            call=call,
            call_name=call_name,
            call_requires_contract=call_requires_contract,
            round_name=round_name,
            user=user,
            user_full_name=user_full_name,
            user_email=user_email,
            is_signed=is_signed,
            has_access=has_access,
            created_by_full_name=created_by_full_name,
            created=created,
            modified=modified,
            round_=round_,
            expert_signed_on=expert_signed_on,
            ju_signed_on=ju_signed_on,
            signed_on=signed_on,
            reference=reference,
            notes=notes,
        )

        expert_contract.additional_properties = d
        return expert_contract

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
