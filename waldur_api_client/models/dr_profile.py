import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.dr_profile_capability import DRProfileCapability
    from ..models.dr_profile_externals import DRProfileExternals
    from ..models.dr_profile_networks import DRProfileNetworks
    from ..models.dr_profile_platform import DRProfilePlatform


T = TypeVar("T", bound="DRProfile")


@_attrs_define
class DRProfile:
    """
    Attributes:
        url (str):
        uuid (UUID):
        name (str):
        customer (UUID):
        target_name (str):
        created (datetime.datetime):
        modified (datetime.datetime):
        target_offering (Union[None, UUID, Unset]):
        target_project (Union[None, UUID, Unset]):
        platform (Union[Unset, DRProfilePlatform]): Landing zones by name, as in the manifest's profiles.
        networks (Union[Unset, DRProfileNetworks]):
        externals (Union[Unset, DRProfileExternals]):
        capability (Union[Unset, DRProfileCapability]): The target's capability descriptor (drim.capability/v1).
    """

    url: str
    uuid: UUID
    name: str
    customer: UUID
    target_name: str
    created: datetime.datetime
    modified: datetime.datetime
    target_offering: Union[None, UUID, Unset] = UNSET
    target_project: Union[None, UUID, Unset] = UNSET
    platform: Union[Unset, "DRProfilePlatform"] = UNSET
    networks: Union[Unset, "DRProfileNetworks"] = UNSET
    externals: Union[Unset, "DRProfileExternals"] = UNSET
    capability: Union[Unset, "DRProfileCapability"] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        name = self.name

        customer = str(self.customer)

        target_name = self.target_name

        created = self.created.isoformat()

        modified = self.modified.isoformat()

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

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "name": name,
                "customer": customer,
                "target_name": target_name,
                "created": created,
                "modified": modified,
            }
        )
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.dr_profile_capability import DRProfileCapability
        from ..models.dr_profile_externals import DRProfileExternals
        from ..models.dr_profile_networks import DRProfileNetworks
        from ..models.dr_profile_platform import DRProfilePlatform

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        customer = UUID(d.pop("customer"))

        target_name = d.pop("target_name")

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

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
        platform: Union[Unset, DRProfilePlatform]
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = DRProfilePlatform.from_dict(_platform)

        _networks = d.pop("networks", UNSET)
        networks: Union[Unset, DRProfileNetworks]
        if isinstance(_networks, Unset):
            networks = UNSET
        else:
            networks = DRProfileNetworks.from_dict(_networks)

        _externals = d.pop("externals", UNSET)
        externals: Union[Unset, DRProfileExternals]
        if isinstance(_externals, Unset):
            externals = UNSET
        else:
            externals = DRProfileExternals.from_dict(_externals)

        _capability = d.pop("capability", UNSET)
        capability: Union[Unset, DRProfileCapability]
        if isinstance(_capability, Unset):
            capability = UNSET
        else:
            capability = DRProfileCapability.from_dict(_capability)

        dr_profile = cls(
            url=url,
            uuid=uuid,
            name=name,
            customer=customer,
            target_name=target_name,
            created=created,
            modified=modified,
            target_offering=target_offering,
            target_project=target_project,
            platform=platform,
            networks=networks,
            externals=externals,
            capability=capability,
        )

        dr_profile.additional_properties = d
        return dr_profile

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
