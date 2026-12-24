import datetime
from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.environment_kind_enum import EnvironmentKindEnum
from ..models.infosystem_state_enum import InfosystemStateEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.infosystem_environment_ref import InfosystemEnvironmentRef


T = TypeVar("T", bound="InfosystemEnvironment")


@_attrs_define
class InfosystemEnvironment:
    """
    Attributes:
        url (str):
        uuid (UUID):
        name (str):
        infosystem_name (str):
        customer_name (str):
        project_name (Union[None, str]):
        external_ref (str): Identifier in an external register, such as RIHA.
        components_count (int):
        referenced_by (list['InfosystemEnvironmentRef']): Other infosystems with a reference to any of its components,
            which deleting it leaves broken. Only those the caller may see are named; referenced_by_hidden_count counts the
            rest.
        referenced_by_hidden_count (int):
        created (datetime.datetime):
        modified (datetime.datetime):
        description (Union[Unset, str]):
        infosystem (Union[Unset, UUID]): The infosystem the environment belongs to. Without it, an infosystem of the
            environment's name is created in the organization.
        kind (Union[Unset, EnvironmentKindEnum]):
        customer (Union[Unset, UUID]): The organization; taken from the infosystem when it is named.
        project (Union[None, UUID, Unset]):
        state (Union[Unset, InfosystemStateEnum]):
        availability_target (Union[None, Unset, str]): The availability the service should reach, in percent. The
            analysis says whether the calculated one meets it.
    """

    url: str
    uuid: UUID
    name: str
    infosystem_name: str
    customer_name: str
    project_name: Union[None, str]
    external_ref: str
    components_count: int
    referenced_by: list["InfosystemEnvironmentRef"]
    referenced_by_hidden_count: int
    created: datetime.datetime
    modified: datetime.datetime
    description: Union[Unset, str] = UNSET
    infosystem: Union[Unset, UUID] = UNSET
    kind: Union[Unset, EnvironmentKindEnum] = UNSET
    customer: Union[Unset, UUID] = UNSET
    project: Union[None, UUID, Unset] = UNSET
    state: Union[Unset, InfosystemStateEnum] = UNSET
    availability_target: Union[None, Unset, str] = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        uuid = str(self.uuid)

        name = self.name

        infosystem_name = self.infosystem_name

        customer_name = self.customer_name

        project_name: Union[None, str]
        project_name = self.project_name

        external_ref = self.external_ref

        components_count = self.components_count

        referenced_by = []
        for referenced_by_item_data in self.referenced_by:
            referenced_by_item = referenced_by_item_data.to_dict()
            referenced_by.append(referenced_by_item)

        referenced_by_hidden_count = self.referenced_by_hidden_count

        created = self.created.isoformat()

        modified = self.modified.isoformat()

        description = self.description

        infosystem: Union[Unset, str] = UNSET
        if not isinstance(self.infosystem, Unset):
            infosystem = str(self.infosystem)

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        customer: Union[Unset, str] = UNSET
        if not isinstance(self.customer, Unset):
            customer = str(self.customer)

        project: Union[None, Unset, str]
        if isinstance(self.project, Unset):
            project = UNSET
        elif isinstance(self.project, UUID):
            project = str(self.project)
        else:
            project = self.project

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state.value

        availability_target: Union[None, Unset, str]
        if isinstance(self.availability_target, Unset):
            availability_target = UNSET
        else:
            availability_target = self.availability_target

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "url": url,
                "uuid": uuid,
                "name": name,
                "infosystem_name": infosystem_name,
                "customer_name": customer_name,
                "project_name": project_name,
                "external_ref": external_ref,
                "components_count": components_count,
                "referenced_by": referenced_by,
                "referenced_by_hidden_count": referenced_by_hidden_count,
                "created": created,
                "modified": modified,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if infosystem is not UNSET:
            field_dict["infosystem"] = infosystem
        if kind is not UNSET:
            field_dict["kind"] = kind
        if customer is not UNSET:
            field_dict["customer"] = customer
        if project is not UNSET:
            field_dict["project"] = project
        if state is not UNSET:
            field_dict["state"] = state
        if availability_target is not UNSET:
            field_dict["availability_target"] = availability_target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.infosystem_environment_ref import InfosystemEnvironmentRef

        d = dict(src_dict)
        url = d.pop("url")

        uuid = UUID(d.pop("uuid"))

        name = d.pop("name")

        infosystem_name = d.pop("infosystem_name")

        customer_name = d.pop("customer_name")

        def _parse_project_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        project_name = _parse_project_name(d.pop("project_name"))

        external_ref = d.pop("external_ref")

        components_count = d.pop("components_count")

        referenced_by = []
        _referenced_by = d.pop("referenced_by")
        for referenced_by_item_data in _referenced_by:
            referenced_by_item = InfosystemEnvironmentRef.from_dict(referenced_by_item_data)

            referenced_by.append(referenced_by_item)

        referenced_by_hidden_count = d.pop("referenced_by_hidden_count")

        created = isoparse(d.pop("created"))

        modified = isoparse(d.pop("modified"))

        description = d.pop("description", UNSET)

        _infosystem = d.pop("infosystem", UNSET)
        infosystem: Union[Unset, UUID]
        if isinstance(_infosystem, Unset):
            infosystem = UNSET
        else:
            infosystem = UUID(_infosystem)

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, EnvironmentKindEnum]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = EnvironmentKindEnum(_kind)

        _customer = d.pop("customer", UNSET)
        customer: Union[Unset, UUID]
        if isinstance(_customer, Unset):
            customer = UNSET
        else:
            customer = UUID(_customer)

        def _parse_project(data: object) -> Union[None, UUID, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                project_type_0 = UUID(data)

                return project_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, UUID, Unset], data)

        project = _parse_project(d.pop("project", UNSET))

        _state = d.pop("state", UNSET)
        state: Union[Unset, InfosystemStateEnum]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = InfosystemStateEnum(_state)

        def _parse_availability_target(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        availability_target = _parse_availability_target(d.pop("availability_target", UNSET))

        infosystem_environment = cls(
            url=url,
            uuid=uuid,
            name=name,
            infosystem_name=infosystem_name,
            customer_name=customer_name,
            project_name=project_name,
            external_ref=external_ref,
            components_count=components_count,
            referenced_by=referenced_by,
            referenced_by_hidden_count=referenced_by_hidden_count,
            created=created,
            modified=modified,
            description=description,
            infosystem=infosystem,
            kind=kind,
            customer=customer,
            project=project,
            state=state,
            availability_target=availability_target,
        )

        infosystem_environment.additional_properties = d
        return infosystem_environment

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
