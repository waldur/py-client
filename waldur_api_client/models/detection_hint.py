from collections.abc import Mapping as _Mapping
from typing import TYPE_CHECKING, Any, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.detection_hint_rule import DetectionHintRule
    from ..models.detection_hint_via_type_0 import DetectionHintViaType0


T = TypeVar("T", bound="DetectionHint")


@_attrs_define
class DetectionHint:
    """
    Attributes:
        from_component (str): Name of the component.
        to_component (str): Name of the component.
        port (Union[None, int]): Null when the rule admits any port.
        protocol (Union[None, str]):
        confidence (str): high: a rule names this source (a remote group, or a range holding its address alone). low:
            the rule admits a whole subnet or range, or the hint is a guess; check before relying on it.
        reason (str): Why this is not a suggestion: the rule admits any port from the group, there is no shared network
            or router, or the egress rules of the source do not admit the traffic.
        rule (DetectionHintRule): The ingress rule.
        via (Union['DetectionHintViaType0', None]): The network, subnet or router of the path, when there is one.
    """

    from_component: str
    to_component: str
    port: Union[None, int]
    protocol: Union[None, str]
    confidence: str
    reason: str
    rule: "DetectionHintRule"
    via: Union["DetectionHintViaType0", None]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.detection_hint_via_type_0 import DetectionHintViaType0

        from_component = self.from_component

        to_component = self.to_component

        port: Union[None, int]
        port = self.port

        protocol: Union[None, str]
        protocol = self.protocol

        confidence = self.confidence

        reason = self.reason

        rule = self.rule.to_dict()

        via: Union[None, dict[str, Any]]
        if isinstance(self.via, DetectionHintViaType0):
            via = self.via.to_dict()
        else:
            via = self.via

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "from_component": from_component,
                "to_component": to_component,
                "port": port,
                "protocol": protocol,
                "confidence": confidence,
                "reason": reason,
                "rule": rule,
                "via": via,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: _Mapping[str, Any]) -> T:
        from ..models.detection_hint_rule import DetectionHintRule
        from ..models.detection_hint_via_type_0 import DetectionHintViaType0

        d = dict(src_dict)
        from_component = d.pop("from_component")

        to_component = d.pop("to_component")

        def _parse_port(data: object) -> Union[None, int]:
            if data is None:
                return data
            return cast(Union[None, int], data)

        port = _parse_port(d.pop("port"))

        def _parse_protocol(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        protocol = _parse_protocol(d.pop("protocol"))

        confidence = d.pop("confidence")

        reason = d.pop("reason")

        rule = DetectionHintRule.from_dict(d.pop("rule"))

        def _parse_via(data: object) -> Union["DetectionHintViaType0", None]:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                via_type_0 = DetectionHintViaType0.from_dict(data)

                return via_type_0
            except:  # noqa: E722
                pass
            return cast(Union["DetectionHintViaType0", None], data)

        via = _parse_via(d.pop("via"))

        detection_hint = cls(
            from_component=from_component,
            to_component=to_component,
            port=port,
            protocol=protocol,
            confidence=confidence,
            reason=reason,
            rule=rule,
            via=via,
        )

        detection_hint.additional_properties = d
        return detection_hint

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
