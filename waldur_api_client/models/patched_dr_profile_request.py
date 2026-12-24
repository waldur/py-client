from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.capability_name_enum import CapabilityNameEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.patched_dr_profile_request_capability import PatchedDRProfileRequestCapability
    from ..models.patched_dr_profile_request_externals import PatchedDRProfileRequestExternals
    from ..models.patched_dr_profile_request_networks import PatchedDRProfileRequestNetworks
    from ..models.patched_dr_profile_request_platform import PatchedDRProfileRequestPlatform


T = TypeVar("T", bound="PatchedDRProfileRequest")


@_attrs_define
class PatchedDRProfileRequest:
    """
    Attributes:
        name (Union[Unset, str]):
        customer (Union[Unset, UUID]):
        target_offering (Union[None, UUID, Unset]):
        target_project (Union[None, UUID, Unset]):
        platform (Union[Unset, PatchedDRProfileRequestPlatform]): Landing zones by name, as in the manifest's profiles.
        networks (Union[Unset, PatchedDRProfileRequestNetworks]):
        externals (Union[Unset, PatchedDRProfileRequestExternals]):
        capability (Union[Unset, PatchedDRProfileRequestCapability]): The target's capability descriptor
            (drim.capability/v1).
        capability_name (Union[Unset, CapabilityNameEnum]):
    """

    name: Union[Unset, str] = UNSET
    customer: Union[Unset, UUID] = UNSET
    target_offering: Union[None, UUID, Unset] = UNSET
    target_project: Union[None, UUID, Unset] = UNSET
    platform: Union[Unset, "PatchedDRProfileRequestPlatform"] = UNSET
    networks: Union[Unset, "PatchedDRProfileRequestNetworks"] = UNSET
    externals: Union[Unset, "PatchedDRProfileRequestExternals"] = UNSET
    capability: Union[Unset, "PatchedDRProfileRequestCapability"] = UNSET
    capability_name: Union[Unset, CapabilityNameEnum] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        customer: Union[Unset, str] = UNSET
        if not isinstance(self.customer, Unset):
            customer = str(self.customer)

        target_offering: Union[None, Unset, str]
        if isinstance(self.target_offering, Unset):
            target_offering = UNSET
        elif isinstance(self.target_offering, UUID):
            target_offering = str(self.target_offering)
        else:
            target_offering = self.target_offering

        target_project: Union[None, Unset, str]
        if isinstance(self.target_project, Unset):
            target_project = UNSET
        elif isinstance(self.target_project, UUID):
            target_project = str(self.target_project)
        else:
            target_project = self.target_project

        platform: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.to_dict()

        networks: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.networks, Unset):
            networks = self.networks.to_dict()

        externals: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.externals, Unset):
            externals = self.externals.to_dict()

        capability: Union[Unset, dict[str, Any]] = UNSET
        if not isinstance(self.capability, Unset):
            capability = self.capability.to_dict()

        capability_name: Union[Unset, str] = UNSET
        if not isinstance(self.capability_name, Unset):
            capability_name = self.capability_name.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if customer is not UNSET:
            field_dict["customer"] = customer
        if target_offering is not UNSET:
            field_dict["target_offering"] = target_offering
        if target_project is not UNSET:
            field_dict["target_project"] = target_project
        if platform is not UNSET:
            field_dict["platform"] = platform
        if networks is not UNSET:
            field_dict["networks"] = networks
        if externals is not UNSET:
            field_dict["externals"] = externals
        if capability is not UNSET:
            field_dict["capability"] = capability
        if capability_name is not UNSET:
            field_dict["capability_name"] = capability_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.patched_dr_profile_request_capability import PatchedDRProfileRequestCapability
        from ..models.patched_dr_profile_request_externals import PatchedDRProfileRequestExternals
        from ..models.patched_dr_profile_request_networks import PatchedDRProfileRequestNetworks
        from ..models.patched_dr_profile_request_platform import PatchedDRProfileRequestPlatform

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        _customer = d.pop("customer", UNSET)
        customer: Union[Unset, UUID]
        if isinstance(_customer, Unset):
            customer = UNSET
        else:
            customer = UUID(_customer)

        def _parse_target_offering(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                target_offering_type_0 = UUID(data)

                return target_offering_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        target_offering = _parse_target_offering(d.pop("target_offering", UNSET))

        def _parse_target_project(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                target_project_type_0 = UUID(data)

                return target_project_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        target_project = _parse_target_project(d.pop("target_project", UNSET))

        _platform = d.pop("platform", UNSET)
        platform: Union[Unset, PatchedDRProfileRequestPlatform]
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = PatchedDRProfileRequestPlatform.from_dict(_platform)

        _networks = d.pop("networks", UNSET)
        networks: Union[Unset, PatchedDRProfileRequestNetworks]
        if isinstance(_networks, Unset):
            networks = UNSET
        else:
            networks = PatchedDRProfileRequestNetworks.from_dict(_networks)

        _externals = d.pop("externals", UNSET)
        externals: Union[Unset, PatchedDRProfileRequestExternals]
        if isinstance(_externals, Unset):
            externals = UNSET
        else:
            externals = PatchedDRProfileRequestExternals.from_dict(_externals)

        _capability = d.pop("capability", UNSET)
        capability: Union[Unset, PatchedDRProfileRequestCapability]
        if isinstance(_capability, Unset):
            capability = UNSET
        else:
            capability = PatchedDRProfileRequestCapability.from_dict(_capability)

        _capability_name = d.pop("capability_name", UNSET)
        capability_name: Union[Unset, CapabilityNameEnum]
        if isinstance(_capability_name, Unset):
            capability_name = UNSET
        else:
            capability_name = CapabilityNameEnum(_capability_name)

        patched_dr_profile_request = cls(
            name=name,
            customer=customer,
            target_offering=target_offering,
            target_project=target_project,
            platform=platform,
            networks=networks,
            externals=externals,
            capability=capability,
            capability_name=capability_name,
        )

        patched_dr_profile_request.additional_properties = d
        return patched_dr_profile_request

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
