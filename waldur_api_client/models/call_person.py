import datetime
from collections.abc import Mapping as _Mapping
from typing import Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.call_person_kind_enum import CallPersonKindEnum
from ..models.call_person_scope_type_enum import CallPersonScopeTypeEnum

T = TypeVar("T", bound="CallPerson")


@_attrs_define
class CallPerson:
    """
    Attributes:
        user_uuid (UUID):
        user_username (str):
        user_full_name (str):
        user_email (str):
        kind (CallPersonKindEnum):
        position_name (Union[None, str]): The role's name, for a call role or an evaluator role.
        position_uuid (Union[None, UUID]): The role's UUID, for a call role or an evaluator role.
        scope_type (CallPersonScopeTypeEnum):
        scope_uuid (UUID):
        scope_name (str):
        scope_slug (Union[None, str]):
        is_lead (bool): Whether the evaluator role's holder is its lead.
        contract_signed_on (Union[None, datetime.date]): When the expert contract was fully signed.
        since (Union[None, datetime.datetime]): When the role was granted, the evaluator role assigned or the contract
            recorded; empty for a chair's or a panel member's seat.
        expiration_time (Union[None, datetime.datetime]): When a call role's grant expires.
    """

    user_uuid: UUID
    user_username: str
    user_full_name: str
    user_email: str
    kind: CallPersonKindEnum
    position_name: Union[None, str]
    position_uuid: Union[None, UUID]
    scope_type: CallPersonScopeTypeEnum
    scope_uuid: UUID
    scope_name: str
    scope_slug: Union[None, str]
    is_lead: bool
    contract_signed_on: Union[None, datetime.date]
    since: Union[None, datetime.datetime]
    expiration_time: Union[None, datetime.datetime]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_uuid = str(self.user_uuid)

        user_username = self.user_username

        user_full_name = self.user_full_name

        user_email = self.user_email

        kind = self.kind.value

        position_name: Union[None, str]
        position_name = self.position_name

        position_uuid: Union[None, str]
        if isinstance(self.position_uuid, UUID):
            position_uuid = str(self.position_uuid)
        else:
            position_uuid = self.position_uuid

        scope_type = self.scope_type.value

        scope_uuid = str(self.scope_uuid)

        scope_name = self.scope_name

        scope_slug: Union[None, str]
        scope_slug = self.scope_slug

        is_lead = self.is_lead

        contract_signed_on: Union[None, str]
        if isinstance(self.contract_signed_on, datetime.date):
            contract_signed_on = self.contract_signed_on.isoformat()
        else:
            contract_signed_on = self.contract_signed_on

        since: Union[None, str]
        if isinstance(self.since, datetime.datetime):
            since = self.since.isoformat()
        else:
            since = self.since

        expiration_time: Union[None, str]
        if isinstance(self.expiration_time, datetime.datetime):
            expiration_time = self.expiration_time.isoformat()
        else:
            expiration_time = self.expiration_time

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_uuid": user_uuid,
                "user_username": user_username,
                "user_full_name": user_full_name,
                "user_email": user_email,
                "kind": kind,
                "position_name": position_name,
                "position_uuid": position_uuid,
                "scope_type": scope_type,
                "scope_uuid": scope_uuid,
                "scope_name": scope_name,
                "scope_slug": scope_slug,
                "is_lead": is_lead,
                "contract_signed_on": contract_signed_on,
                "since": since,
                "expiration_time": expiration_time,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_uuid = UUID(d.pop("user_uuid"))

        user_username = d.pop("user_username")

        user_full_name = d.pop("user_full_name")

        user_email = d.pop("user_email")

        kind = CallPersonKindEnum(d.pop("kind"))

        def _parse_position_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        position_name = _parse_position_name(d.pop("position_name"))

        def _parse_position_uuid(data: object) -> Union[None, UUID]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                position_uuid_type_0 = UUID(data)

                return position_uuid_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID], data)

        position_uuid = _parse_position_uuid(d.pop("position_uuid"))

        scope_type = CallPersonScopeTypeEnum(d.pop("scope_type"))

        scope_uuid = UUID(d.pop("scope_uuid"))

        scope_name = d.pop("scope_name")

        def _parse_scope_slug(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        scope_slug = _parse_scope_slug(d.pop("scope_slug"))

        is_lead = d.pop("is_lead")

        def _parse_contract_signed_on(data: object) -> Union[None, datetime.date]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_signed_on_type_0 = isoparse(data).date()

                return contract_signed_on_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.date], data)

        contract_signed_on = _parse_contract_signed_on(d.pop("contract_signed_on"))

        def _parse_since(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                since_type_0 = isoparse(data)

                return since_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        since = _parse_since(d.pop("since"))

        def _parse_expiration_time(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expiration_time_type_0 = isoparse(data)

                return expiration_time_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        expiration_time = _parse_expiration_time(d.pop("expiration_time"))

        call_person = cls(
            user_uuid=user_uuid,
            user_username=user_username,
            user_full_name=user_full_name,
            user_email=user_email,
            kind=kind,
            position_name=position_name,
            position_uuid=position_uuid,
            scope_type=scope_type,
            scope_uuid=scope_uuid,
            scope_name=scope_name,
            scope_slug=scope_slug,
            is_lead=is_lead,
            contract_signed_on=contract_signed_on,
            since=since,
            expiration_time=expiration_time,
        )

        call_person.additional_properties = d
        return call_person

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
