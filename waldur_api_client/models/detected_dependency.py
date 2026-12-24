from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.detected_dependency_detail import DetectedDependencyDetail


T = TypeVar("T", bound="DetectedDependency")


@_attrs_define
class DetectedDependency:
    """
    Attributes:
        from_component (str): Name of a proposed component.
        to_component (str): Name of a proposed component.
        type_ (str): depends_on: the component does not start or work without the other one; these give a start order
            and may not form a cycle. connects_to: traffic only, for information.
        criticality (str): hard: the component fails when the other one fails. soft: it degrades but keeps working.
        port (int):
        protocol (str):
        confidence (str): high: a rule names this source (a remote group, or a range holding its address alone). low:
            the rule admits a whole subnet or range, or the hint is a guess; check before relying on it.
        detail (DetectedDependencyDetail):
    """

    from_component: str
    to_component: str
    type_: str
    criticality: str
    port: int
    protocol: str
    confidence: str
    detail: "DetectedDependencyDetail"
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_component = self.from_component

        to_component = self.to_component

        type_ = self.type_

        criticality = self.criticality

        port = self.port

        protocol = self.protocol

        confidence = self.confidence

        detail = self.detail.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from_component": from_component,
                "to_component": to_component,
                "type": type_,
                "criticality": criticality,
                "port": port,
                "protocol": protocol,
                "confidence": confidence,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.detected_dependency_detail import DetectedDependencyDetail

        d = dict(src_dict)
        from_component = d.pop("from_component")

        to_component = d.pop("to_component")

        type_ = d.pop("type")

        criticality = d.pop("criticality")

        port = d.pop("port")

        protocol = d.pop("protocol")

        confidence = d.pop("confidence")

        detail = DetectedDependencyDetail.from_dict(d.pop("detail"))

        detected_dependency = cls(
            from_component=from_component,
            to_component=to_component,
            type_=type_,
            criticality=criticality,
            port=port,
            protocol=protocol,
            confidence=confidence,
            detail=detail,
        )

        detected_dependency.additional_properties = d
        return detected_dependency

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
