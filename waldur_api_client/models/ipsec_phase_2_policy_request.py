from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ipsec_dh_group_enum import IpsecDhGroupEnum
from ..models.ipsec_encryption_enum import IpsecEncryptionEnum
from ..models.ipsec_integrity_enum import IpsecIntegrityEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ipsec_phase_2_request import IpsecPhase2Request


T = TypeVar("T", bound="IpsecPhase2PolicyRequest")


@_attrs_define
class IpsecPhase2PolicyRequest:
    """
    Attributes:
        encryption (Union[Unset, list[IpsecEncryptionEnum]]): Allowed. Every algorithm when omitted.
        integrity (Union[Unset, list[IpsecIntegrityEnum]]): Allowed. Every algorithm but sha1 when omitted.
        pfs_groups (Union[Unset, list[Union[IpsecDhGroupEnum, None]]]): Allowed. Every group but 2 and 5 when omitted.
            Null allows no perfect forward secrecy.
        lifetime_min (Union[Unset, int]):
        lifetime_max (Union[Unset, int]):
        defaults (Union[Unset, IpsecPhase2Request]):
    """

    encryption: Union[Unset, list[IpsecEncryptionEnum]] = UNSET
    integrity: Union[Unset, list[IpsecIntegrityEnum]] = UNSET
    pfs_groups: Union[Unset, list[Union[IpsecDhGroupEnum, None]]] = UNSET
    lifetime_min: Union[Unset, int] = UNSET
    lifetime_max: Union[Unset, int] = UNSET
    defaults: Union[Unset, "IpsecPhase2Request"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        encryption: Union[Unset, list[str]] = UNSET
        if not isinstance(self.encryption, Unset):
            encryption = []
            for encryption_item_data in self.encryption:
                encryption_item = encryption_item_data.value
                encryption.append(encryption_item)

        integrity: Union[Unset, list[str]] = UNSET
        if not isinstance(self.integrity, Unset):
            integrity = []
            for integrity_item_data in self.integrity:
                integrity_item = integrity_item_data.value
                integrity.append(integrity_item)

        pfs_groups: Union[Unset, list[Union[None, int]]] = UNSET
        if not isinstance(self.pfs_groups, Unset):
            pfs_groups = []
            for pfs_groups_item_data in self.pfs_groups:
                pfs_groups_item: Union[None, int]
                if isinstance(pfs_groups_item_data, IpsecDhGroupEnum):
                    pfs_groups_item = pfs_groups_item_data.value
                else:
                    pfs_groups_item = pfs_groups_item_data
                pfs_groups.append(pfs_groups_item)

        lifetime_min = self.lifetime_min

        lifetime_max = self.lifetime_max

        defaults: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.defaults, Unset):
            defaults = self.defaults.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if encryption is not UNSET:
            field_dict["encryption"] = encryption
        if integrity is not UNSET:
            field_dict["integrity"] = integrity
        if pfs_groups is not UNSET:
            field_dict["pfs_groups"] = pfs_groups
        if lifetime_min is not UNSET:
            field_dict["lifetime_min"] = lifetime_min
        if lifetime_max is not UNSET:
            field_dict["lifetime_max"] = lifetime_max
        if defaults is not UNSET:
            field_dict["defaults"] = defaults

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.ipsec_phase_2_request import IpsecPhase2Request

        d = dict(src_dict)
        encryption = []
        _encryption = d.pop("encryption", UNSET)
        for encryption_item_data in _encryption or []:
            encryption_item = IpsecEncryptionEnum(encryption_item_data)

            encryption.append(encryption_item)

        integrity = []
        _integrity = d.pop("integrity", UNSET)
        for integrity_item_data in _integrity or []:
            integrity_item = IpsecIntegrityEnum(integrity_item_data)

            integrity.append(integrity_item)

        pfs_groups = []
        _pfs_groups = d.pop("pfs_groups", UNSET)
        for pfs_groups_item_data in _pfs_groups or []:

            def _parse_pfs_groups_item(data: object) -> Union[IpsecDhGroupEnum, None]:
                if data is None:
                    return data
                try:
                    if not isinstance(data, int):
                        raise TypeError()
                    pfs_groups_item_type_0 = IpsecDhGroupEnum(data)

                    return pfs_groups_item_type_0
                except:  # noqa: E722
                    pass
                return cast(Union[IpsecDhGroupEnum, None], data)

            pfs_groups_item = _parse_pfs_groups_item(pfs_groups_item_data)

            pfs_groups.append(pfs_groups_item)

        lifetime_min = d.pop("lifetime_min", UNSET)

        lifetime_max = d.pop("lifetime_max", UNSET)

        _defaults = d.pop("defaults", UNSET)
        defaults: Union[Unset, IpsecPhase2Request]
        if isinstance(_defaults, Unset):
            defaults = UNSET
        else:
            defaults = IpsecPhase2Request.from_dict(_defaults)

        ipsec_phase_2_policy_request = cls(
            encryption=encryption,
            integrity=integrity,
            pfs_groups=pfs_groups,
            lifetime_min=lifetime_min,
            lifetime_max=lifetime_max,
            defaults=defaults,
        )

        ipsec_phase_2_policy_request.additional_properties = d
        return ipsec_phase_2_policy_request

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
