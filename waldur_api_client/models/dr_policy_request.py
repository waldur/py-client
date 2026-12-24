from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.address_mode_enum import AddressModeEnum
from ..models.consistency_enum import ConsistencyEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dr_policy_request_application_checks import DRPolicyRequestApplicationChecks
    from ..models.dr_policy_request_retention import DRPolicyRequestRetention
    from ..models.dr_policy_request_secrets_required import DRPolicyRequestSecretsRequired


T = TypeVar("T", bound="DRPolicyRequest")


@_attrs_define
class DRPolicyRequest:
    """
    Attributes:
        store (Union[None, UUID, Unset]):
        profiles (Union[Unset, list[UUID]]):
        schedule (Union[Unset, str]):
        retention (Union[Unset, DRPolicyRequestRetention]):
        validate_every (Union[None, Unset, str]): How often the newest package is validated: "1d", "7d" or seconds;
            never when empty. Example: 4h.
        rpo (Union[None, Unset, str]): Recovery point objective: "30m", "4h", "2d" or seconds. Example: 4h.
        rto (Union[None, Unset, str]): Recovery time objective: "30m", "4h", "2d" or seconds. Example: 4h.
        consistency (Union[Unset, ConsistencyEnum]):
        address_mode (Union[Unset, AddressModeEnum]):
        secrets_required (Union[Unset, DRPolicyRequestSecretsRequired]): Names of the secrets an operator supplies on
            restore; never values.
        application_checks (Union[Unset, DRPolicyRequestApplicationChecks]): Application-level checks (level 3), in the
            manifest's form.
        report_key_fingerprint (Union[Unset, str]): Fingerprint of the key validation reports must be signed with; any
            key when empty.
    """

    store: Union[None, UUID, Unset] = UNSET
    profiles: Union[Unset, list[UUID]] = UNSET
    schedule: Union[Unset, str] = UNSET
    retention: Union[Unset, "DRPolicyRequestRetention"] = UNSET
    validate_every: Union[None, Unset, str] = UNSET
    rpo: Union[None, Unset, str] = UNSET
    rto: Union[None, Unset, str] = UNSET
    consistency: Union[Unset, ConsistencyEnum] = UNSET
    address_mode: Union[Unset, AddressModeEnum] = UNSET
    secrets_required: Union[Unset, "DRPolicyRequestSecretsRequired"] = UNSET
    application_checks: Union[Unset, "DRPolicyRequestApplicationChecks"] = UNSET
    report_key_fingerprint: Union[Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        store: Union[None, Unset, str]
        if isinstance(self.store, Unset):
            store = UNSET
        elif isinstance(self.store, UUID):
            store = str(self.store)
        else:
            store = self.store

        profiles: Union[Unset, list[str]] = UNSET
        if not isinstance(self.profiles, Unset):
            profiles = []
            for profiles_item_data in self.profiles:
                profiles_item = str(profiles_item_data)
                profiles.append(profiles_item)

        schedule = self.schedule

        retention: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.retention, Unset):
            retention = self.retention.to_dict()

        validate_every: Union[None, Unset, str]
        if isinstance(self.validate_every, Unset):
            validate_every = UNSET
        else:
            validate_every = self.validate_every

        rpo: Union[None, Unset, str]
        if isinstance(self.rpo, Unset):
            rpo = UNSET
        else:
            rpo = self.rpo

        rto: Union[None, Unset, str]
        if isinstance(self.rto, Unset):
            rto = UNSET
        else:
            rto = self.rto

        consistency: Union[Unset, str] = UNSET
        if not isinstance(self.consistency, Unset):
            consistency = self.consistency.value

        address_mode: Union[Unset, str] = UNSET
        if not isinstance(self.address_mode, Unset):
            address_mode = self.address_mode.value

        secrets_required: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.secrets_required, Unset):
            secrets_required = self.secrets_required.to_dict()

        application_checks: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.application_checks, Unset):
            application_checks = self.application_checks.to_dict()

        report_key_fingerprint = self.report_key_fingerprint

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if store is not UNSET:
            field_dict["store"] = store
        if profiles is not UNSET:
            field_dict["profiles"] = profiles
        if schedule is not UNSET:
            field_dict["schedule"] = schedule
        if retention is not UNSET:
            field_dict["retention"] = retention
        if validate_every is not UNSET:
            field_dict["validate_every"] = validate_every
        if rpo is not UNSET:
            field_dict["rpo"] = rpo
        if rto is not UNSET:
            field_dict["rto"] = rto
        if consistency is not UNSET:
            field_dict["consistency"] = consistency
        if address_mode is not UNSET:
            field_dict["address_mode"] = address_mode
        if secrets_required is not UNSET:
            field_dict["secrets_required"] = secrets_required
        if application_checks is not UNSET:
            field_dict["application_checks"] = application_checks
        if report_key_fingerprint is not UNSET:
            field_dict["report_key_fingerprint"] = report_key_fingerprint

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_policy_request_application_checks import DRPolicyRequestApplicationChecks
        from ..models.dr_policy_request_retention import DRPolicyRequestRetention
        from ..models.dr_policy_request_secrets_required import DRPolicyRequestSecretsRequired

        d = dict(src_dict)

        def _parse_store(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                store_type_0 = UUID(data)

                return store_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        store = _parse_store(d.pop("store", UNSET))

        profiles = []
        _profiles = d.pop("profiles", UNSET)
        for profiles_item_data in _profiles or []:
            profiles_item = UUID(profiles_item_data)

            profiles.append(profiles_item)

        schedule = d.pop("schedule", UNSET)

        _retention = d.pop("retention", UNSET)
        retention: Union[Unset, DRPolicyRequestRetention]
        if isinstance(_retention, Unset):
            retention = UNSET
        else:
            retention = DRPolicyRequestRetention.from_dict(_retention)

        def _parse_validate_every(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        validate_every = _parse_validate_every(d.pop("validate_every", UNSET))

        def _parse_rpo(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        rpo = _parse_rpo(d.pop("rpo", UNSET))

        def _parse_rto(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        rto = _parse_rto(d.pop("rto", UNSET))

        _consistency = d.pop("consistency", UNSET)
        consistency: Union[Unset, ConsistencyEnum]
        if isinstance(_consistency, Unset):
            consistency = UNSET
        else:
            consistency = ConsistencyEnum(_consistency)

        _address_mode = d.pop("address_mode", UNSET)
        address_mode: Union[Unset, AddressModeEnum]
        if isinstance(_address_mode, Unset):
            address_mode = UNSET
        else:
            address_mode = AddressModeEnum(_address_mode)

        _secrets_required = d.pop("secrets_required", UNSET)
        secrets_required: Union[Unset, DRPolicyRequestSecretsRequired]
        if isinstance(_secrets_required, Unset):
            secrets_required = UNSET
        else:
            secrets_required = DRPolicyRequestSecretsRequired.from_dict(_secrets_required)

        _application_checks = d.pop("application_checks", UNSET)
        application_checks: Union[Unset, DRPolicyRequestApplicationChecks]
        if isinstance(_application_checks, Unset):
            application_checks = UNSET
        else:
            application_checks = DRPolicyRequestApplicationChecks.from_dict(_application_checks)

        report_key_fingerprint = d.pop("report_key_fingerprint", UNSET)

        dr_policy_request = cls(
            store=store,
            profiles=profiles,
            schedule=schedule,
            retention=retention,
            validate_every=validate_every,
            rpo=rpo,
            rto=rto,
            consistency=consistency,
            address_mode=address_mode,
            secrets_required=secrets_required,
            application_checks=application_checks,
            report_key_fingerprint=report_key_fingerprint,
        )

        dr_policy_request.additional_properties = d
        return dr_policy_request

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
