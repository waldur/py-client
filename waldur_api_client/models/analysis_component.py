from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.analysis_binding import AnalysisBinding
    from ..models.analysis_component_declared_type_0 import AnalysisComponentDeclaredType0
    from ..models.analysis_held_elsewhere import AnalysisHeldElsewhere
    from ..models.analysis_referenced import AnalysisReferenced


T = TypeVar("T", bound="AnalysisComponent")


@_attrs_define
class AnalysisComponent:
    """
    Attributes:
        uuid (str):
        name (str):
        role (str):
        kind (str):
        details_hidden (bool): True when the component connects to resources outside the caller's projects, or its
            selector can reach other projects. Every field below is null then, and the component's resources count toward
            none of the infosystem's sites, single points of failure or missing promises. Always false for staff, support
            and holders of a role on the organization.
        live_bindings (Union[None, list['AnalysisBinding']]): The live bindings of the component. Null when
            details_hidden is true.
        count (Union[None, int]): The number of live bindings. Null when details_hidden is true.
        expected_min (Union[None, int]):
        expected_max (Union[None, int]):
        drift (Union[None, list[str]]):
        single_point_of_failure (Union[None, bool]):
        held_elsewhere (Union[None, list['AnalysisHeldElsewhere']]): Selected resources another component holds. Null
            when details_hidden is true.
        declared (Union['AnalysisComponentDeclaredType0', None]): For a reference, those of the referenced component.
        referenced (Union['AnalysisReferenced', None]): For a reference: the component it refers to, whose resources,
            sites and single point of failure the row shows. Null when broken, when the caller may not see the owner's
            infosystem, and for any other kind.
        broken (Union[None, bool]): A reference whose component was deleted: it has no resources. Null when
            details_hidden is true.
    """

    uuid: str
    name: str
    role: str
    kind: str
    details_hidden: bool
    live_bindings: Union[None, list["AnalysisBinding"]]
    count: Union[None, int]
    expected_min: Union[None, int]
    expected_max: Union[None, int]
    drift: Union[None, list[str]]
    single_point_of_failure: Union[None, bool]
    held_elsewhere: Union[None, list["AnalysisHeldElsewhere"]]
    declared: Union["AnalysisComponentDeclaredType0", None]
    referenced: Union["AnalysisReferenced", None]
    broken: Union[None, bool]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.analysis_component_declared_type_0 import AnalysisComponentDeclaredType0
        from ..models.analysis_referenced import AnalysisReferenced

        uuid = self.uuid

        name = self.name

        role = self.role

        kind = self.kind

        details_hidden = self.details_hidden

        live_bindings: Union[None, list[dict[str, Any]]]
        if isinstance(self.live_bindings, list):
            live_bindings = []
            for live_bindings_type_0_item_data in self.live_bindings:
                live_bindings_type_0_item = live_bindings_type_0_item_data.to_dict()
                live_bindings.append(live_bindings_type_0_item)

        else:
            live_bindings = self.live_bindings

        count: Union[None, int]
        count = self.count

        expected_min: Union[None, int]
        expected_min = self.expected_min

        expected_max: Union[None, int]
        expected_max = self.expected_max

        drift: Union[None, list[str]]
        if isinstance(self.drift, list):
            drift = self.drift

        else:
            drift = self.drift

        single_point_of_failure: Union[None, bool]
        single_point_of_failure = self.single_point_of_failure

        held_elsewhere: Union[None, list[dict[str, Any]]]
        if isinstance(self.held_elsewhere, list):
            held_elsewhere = []
            for held_elsewhere_type_0_item_data in self.held_elsewhere:
                held_elsewhere_type_0_item = held_elsewhere_type_0_item_data.to_dict()
                held_elsewhere.append(held_elsewhere_type_0_item)

        else:
            held_elsewhere = self.held_elsewhere

        declared: Union[None, dict[str, Any]]
        if isinstance(self.declared, AnalysisComponentDeclaredType0):
            declared = self.declared.to_dict()
        else:
            declared = self.declared

        referenced: Union[None, dict[str, Any]]
        if isinstance(self.referenced, AnalysisReferenced):
            referenced = self.referenced.to_dict()
        else:
            referenced = self.referenced

        broken: Union[None, bool]
        broken = self.broken

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "uuid": uuid,
                "name": name,
                "role": role,
                "kind": kind,
                "details_hidden": details_hidden,
                "live_bindings": live_bindings,
                "count": count,
                "expected_min": expected_min,
                "expected_max": expected_max,
                "drift": drift,
                "single_point_of_failure": single_point_of_failure,
                "held_elsewhere": held_elsewhere,
                "declared": declared,
                "referenced": referenced,
                "broken": broken,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.analysis_binding import AnalysisBinding
        from ..models.analysis_component_declared_type_0 import AnalysisComponentDeclaredType0
        from ..models.analysis_held_elsewhere import AnalysisHeldElsewhere
        from ..models.analysis_referenced import AnalysisReferenced

        d = dict(src_dict)
        uuid = d.pop("uuid")

        name = d.pop("name")

        role = d.pop("role")

        kind = d.pop("kind")

        details_hidden = d.pop("details_hidden")

        def _parse_live_bindings(data: object) -> Union[None, list["AnalysisBinding"]]:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                live_bindings_type_0 = []
                _live_bindings_type_0 = data
                for live_bindings_type_0_item_data in _live_bindings_type_0:
                    live_bindings_type_0_item = AnalysisBinding.from_dict(live_bindings_type_0_item_data)

                    live_bindings_type_0.append(live_bindings_type_0_item)

                return live_bindings_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, list["AnalysisBinding"]], data)

        live_bindings = _parse_live_bindings(d.pop("live_bindings"))

        def _parse_count(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        count = _parse_count(d.pop("count"))

        def _parse_expected_min(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        expected_min = _parse_expected_min(d.pop("expected_min"))

        def _parse_expected_max(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        expected_max = _parse_expected_max(d.pop("expected_max"))

        def _parse_drift(data: object) -> Union[None, list[str]]:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                drift_type_0 = cast(list[str], data)

                return drift_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, list[str]], data)

        drift = _parse_drift(d.pop("drift"))

        def _parse_single_point_of_failure(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        single_point_of_failure = _parse_single_point_of_failure(d.pop("single_point_of_failure"))

        def _parse_held_elsewhere(data: object) -> Union[None, list["AnalysisHeldElsewhere"]]:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                held_elsewhere_type_0 = []
                _held_elsewhere_type_0 = data
                for held_elsewhere_type_0_item_data in _held_elsewhere_type_0:
                    held_elsewhere_type_0_item = AnalysisHeldElsewhere.from_dict(held_elsewhere_type_0_item_data)

                    held_elsewhere_type_0.append(held_elsewhere_type_0_item)

                return held_elsewhere_type_0
            except:  # noqa: E722
                pass
            return cast(Union[None, list["AnalysisHeldElsewhere"]], data)

        held_elsewhere = _parse_held_elsewhere(d.pop("held_elsewhere"))

        def _parse_declared(data: object) -> Union["AnalysisComponentDeclaredType0", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                declared_type_0 = AnalysisComponentDeclaredType0.from_dict(data)

                return declared_type_0
            except:  # noqa: E722
                pass
            return cast(Union["AnalysisComponentDeclaredType0", None], data)

        declared = _parse_declared(d.pop("declared"))

        def _parse_referenced(data: object) -> Union["AnalysisReferenced", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                referenced_type_1 = AnalysisReferenced.from_dict(data)

                return referenced_type_1
            except:  # noqa: E722
                pass
            return cast(Union["AnalysisReferenced", None], data)

        referenced = _parse_referenced(d.pop("referenced"))

        def _parse_broken(data: object) -> Union[None, bool]:
            if data is None:
                return data
            return cast(Union[None, bool], data)

        broken = _parse_broken(d.pop("broken"))

        analysis_component = cls(
            uuid=uuid,
            name=name,
            role=role,
            kind=kind,
            details_hidden=details_hidden,
            live_bindings=live_bindings,
            count=count,
            expected_min=expected_min,
            expected_max=expected_max,
            drift=drift,
            single_point_of_failure=single_point_of_failure,
            held_elsewhere=held_elsewhere,
            declared=declared,
            referenced=referenced,
            broken=broken,
        )

        analysis_component.additional_properties = d
        return analysis_component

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
