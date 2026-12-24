import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.dr_protection_status_enum import DRProtectionStatusEnum

if TYPE_CHECKING:
    from ..models.dr_public_validation import DRPublicValidation


T = TypeVar("T", bound="DRPublicStatus")


@_attrs_define
class DRPublicStatus:
    """
    Attributes:
        environment_name (str):
        organization_name (str):
        rpo (Union[None, str]):
        rto (Union[None, str]):
        protection_status (DRProtectionStatusEnum):
        last_backup_at (Union[None, datetime.datetime]):
        last_validation (Union['DRPublicValidation', None]):
        validations (list['DRPublicValidation']):
        generated_at (datetime.datetime):
    """

    environment_name: str
    organization_name: str
    rpo: Union[None, str]
    rto: Union[None, str]
    protection_status: DRProtectionStatusEnum
    last_backup_at: Union[None, datetime.datetime]
    last_validation: Union["DRPublicValidation", None]
    validations: list["DRPublicValidation"]
    generated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.dr_public_validation import DRPublicValidation

        environment_name = self.environment_name

        organization_name = self.organization_name

        rpo: Union[None, str]
        rpo = self.rpo

        rto: Union[None, str]
        rto = self.rto

        protection_status = self.protection_status.value

        last_backup_at: Union[None, str]
        if isinstance(self.last_backup_at, datetime.datetime):
            last_backup_at = self.last_backup_at.isoformat()
        else:
            last_backup_at = self.last_backup_at

        last_validation: Union[None, dict[str, Any]]
        if isinstance(self.last_validation, DRPublicValidation):
            last_validation = self.last_validation.to_dict()
        else:
            last_validation = self.last_validation

        validations = []
        for validations_item_data in self.validations:
            validations_item = validations_item_data.to_dict()
            validations.append(validations_item)

        generated_at = self.generated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "environment_name": environment_name,
                "organization_name": organization_name,
                "rpo": rpo,
                "rto": rto,
                "protection_status": protection_status,
                "last_backup_at": last_backup_at,
                "last_validation": last_validation,
                "validations": validations,
                "generated_at": generated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_public_validation import DRPublicValidation

        d = dict(src_dict)
        environment_name = d.pop("environment_name")

        organization_name = d.pop("organization_name")

        def _parse_rpo(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        rpo = _parse_rpo(d.pop("rpo"))

        def _parse_rto(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        rto = _parse_rto(d.pop("rto"))

        protection_status = DRProtectionStatusEnum(d.pop("protection_status"))

        def _parse_last_backup_at(data: object) -> Union[None, datetime.datetime]:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_backup_at_type_0 = isoparse(data)

                return last_backup_at_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, datetime.datetime], data)

        last_backup_at = _parse_last_backup_at(d.pop("last_backup_at"))

        def _parse_last_validation(data: object) -> Union["DRPublicValidation", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                last_validation_type_1 = DRPublicValidation.from_dict(data)

                return last_validation_type_1
            except:  # noqa: E722
                pass
            return cast(Union["DRPublicValidation", None], data)

        last_validation = _parse_last_validation(d.pop("last_validation"))

        validations = []
        _validations = d.pop("validations")
        for validations_item_data in _validations:
            validations_item = DRPublicValidation.from_dict(validations_item_data)

            validations.append(validations_item)

        generated_at = isoparse(d.pop("generated_at"))

        dr_public_status = cls(
            environment_name=environment_name,
            organization_name=organization_name,
            rpo=rpo,
            rto=rto,
            protection_status=protection_status,
            last_backup_at=last_backup_at,
            last_validation=last_validation,
            validations=validations,
            generated_at=generated_at,
        )

        dr_public_status.additional_properties = d
        return dr_public_status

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
