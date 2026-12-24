from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.broad_rule import BroadRule
    from ..models.detected_dependency import DetectedDependency
    from ..models.detection_hint import DetectionHint
    from ..models.unfiltered_port import UnfilteredPort


T = TypeVar("T", bound="DetectProposedResult")


@_attrs_define
class DetectProposedResult:
    """
    Attributes:
        hints (list['DetectionHint']): Possible dependencies that are not suggested, with the reason; low confidence.
        broad_rules (list['BroadRule']): Rules admitting a whole subnet or range, which do not tell which source calls
            the component.
        unfiltered_ports (list['UnfilteredPort']): Ports with port security disabled: no security group filters their
            traffic, so no rule says anything about them.
        dependencies (list['DetectedDependency']): High-confidence edges first.
    """

    hints: list["DetectionHint"]
    broad_rules: list["BroadRule"]
    unfiltered_ports: list["UnfilteredPort"]
    dependencies: list["DetectedDependency"]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        hints = []
        for hints_item_data in self.hints:
            hints_item = hints_item_data.to_dict()
            hints.append(hints_item)

        broad_rules = []
        for broad_rules_item_data in self.broad_rules:
            broad_rules_item = broad_rules_item_data.to_dict()
            broad_rules.append(broad_rules_item)

        unfiltered_ports = []
        for unfiltered_ports_item_data in self.unfiltered_ports:
            unfiltered_ports_item = unfiltered_ports_item_data.to_dict()
            unfiltered_ports.append(unfiltered_ports_item)

        dependencies = []
        for dependencies_item_data in self.dependencies:
            dependencies_item = dependencies_item_data.to_dict()
            dependencies.append(dependencies_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "hints": hints,
                "broad_rules": broad_rules,
                "unfiltered_ports": unfiltered_ports,
                "dependencies": dependencies,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.broad_rule import BroadRule
        from ..models.detected_dependency import DetectedDependency
        from ..models.detection_hint import DetectionHint
        from ..models.unfiltered_port import UnfilteredPort

        d = dict(src_dict)
        hints = []
        _hints = d.pop("hints")
        for hints_item_data in _hints:
            hints_item = DetectionHint.from_dict(hints_item_data)

            hints.append(hints_item)

        broad_rules = []
        _broad_rules = d.pop("broad_rules")
        for broad_rules_item_data in _broad_rules:
            broad_rules_item = BroadRule.from_dict(broad_rules_item_data)

            broad_rules.append(broad_rules_item)

        unfiltered_ports = []
        _unfiltered_ports = d.pop("unfiltered_ports")
        for unfiltered_ports_item_data in _unfiltered_ports:
            unfiltered_ports_item = UnfilteredPort.from_dict(unfiltered_ports_item_data)

            unfiltered_ports.append(unfiltered_ports_item)

        dependencies = []
        _dependencies = d.pop("dependencies")
        for dependencies_item_data in _dependencies:
            dependencies_item = DetectedDependency.from_dict(dependencies_item_data)

            dependencies.append(dependencies_item)

        detect_proposed_result = cls(
            hints=hints,
            broad_rules=broad_rules,
            unfiltered_ports=unfiltered_ports,
            dependencies=dependencies,
        )

        detect_proposed_result.additional_properties = d
        return detect_proposed_result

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
