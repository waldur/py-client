from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.adopt_pack_request import AdoptPackRequest
from ...models.offering_metric import OfferingMetric
from ...models.offering_metric_state_enum import OfferingMetricStateEnum
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: AdoptPackRequest,
    definition_uuid: Union[Unset, UUID] = UNSET,
    key: Union[Unset, str] = UNSET,
    offering_uuid: Union[Unset, UUID] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    state: Union[Unset, OfferingMetricStateEnum] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_definition_uuid: Union[Unset, str] = UNSET
    if not isinstance(definition_uuid, Unset):
        json_definition_uuid = str(definition_uuid)
    params["definition_uuid"] = json_definition_uuid

    params["key"] = key

    json_offering_uuid: Union[Unset, str] = UNSET
    if not isinstance(offering_uuid, Unset):
        json_offering_uuid = str(offering_uuid)
    params["offering_uuid"] = json_offering_uuid

    params["page"] = page

    params["page_size"] = page_size

    json_state: Union[Unset, str] = UNSET
    if not isinstance(state, Unset):
        json_state = state.value

    params["state"] = json_state

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/marketplace-offering-metrics/adopt_pack/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> list["OfferingMetric"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = OfferingMetric.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["OfferingMetric"]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AdoptPackRequest,
    definition_uuid: Union[Unset, UUID] = UNSET,
    key: Union[Unset, str] = UNSET,
    offering_uuid: Union[Unset, UUID] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    state: Union[Unset, OfferingMetricStateEnum] = UNSET,
) -> Response[list["OfferingMetric"]]:
    """Adopt a metric pack

     Adopts every active definition of the pack whose key the offering does not report yet. A metric the
    offering already reports is left as it is, whatever its state, so adopting a pack again changes
    nothing. Returns the metrics this call adopted.

    Args:
        definition_uuid (Union[Unset, UUID]):
        key (Union[Unset, str]):
        offering_uuid (Union[Unset, UUID]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        state (Union[Unset, OfferingMetricStateEnum]):
        body (AdoptPackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['OfferingMetric']]
    """

    kwargs = _get_kwargs(
        body=body,
        definition_uuid=definition_uuid,
        key=key,
        offering_uuid=offering_uuid,
        page=page,
        page_size=page_size,
        state=state,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: AdoptPackRequest,
    definition_uuid: Union[Unset, UUID] = UNSET,
    key: Union[Unset, str] = UNSET,
    offering_uuid: Union[Unset, UUID] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    state: Union[Unset, OfferingMetricStateEnum] = UNSET,
) -> list["OfferingMetric"]:
    """Adopt a metric pack

     Adopts every active definition of the pack whose key the offering does not report yet. A metric the
    offering already reports is left as it is, whatever its state, so adopting a pack again changes
    nothing. Returns the metrics this call adopted.

    Args:
        definition_uuid (Union[Unset, UUID]):
        key (Union[Unset, str]):
        offering_uuid (Union[Unset, UUID]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        state (Union[Unset, OfferingMetricStateEnum]):
        body (AdoptPackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['OfferingMetric']
    """

    return sync_detailed(
        client=client,
        body=body,
        definition_uuid=definition_uuid,
        key=key,
        offering_uuid=offering_uuid,
        page=page,
        page_size=page_size,
        state=state,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: AdoptPackRequest,
    definition_uuid: Union[Unset, UUID] = UNSET,
    key: Union[Unset, str] = UNSET,
    offering_uuid: Union[Unset, UUID] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    state: Union[Unset, OfferingMetricStateEnum] = UNSET,
) -> Response[list["OfferingMetric"]]:
    """Adopt a metric pack

     Adopts every active definition of the pack whose key the offering does not report yet. A metric the
    offering already reports is left as it is, whatever its state, so adopting a pack again changes
    nothing. Returns the metrics this call adopted.

    Args:
        definition_uuid (Union[Unset, UUID]):
        key (Union[Unset, str]):
        offering_uuid (Union[Unset, UUID]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        state (Union[Unset, OfferingMetricStateEnum]):
        body (AdoptPackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['OfferingMetric']]
    """

    kwargs = _get_kwargs(
        body=body,
        definition_uuid=definition_uuid,
        key=key,
        offering_uuid=offering_uuid,
        page=page,
        page_size=page_size,
        state=state,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: AdoptPackRequest,
    definition_uuid: Union[Unset, UUID] = UNSET,
    key: Union[Unset, str] = UNSET,
    offering_uuid: Union[Unset, UUID] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
    state: Union[Unset, OfferingMetricStateEnum] = UNSET,
) -> list["OfferingMetric"]:
    """Adopt a metric pack

     Adopts every active definition of the pack whose key the offering does not report yet. A metric the
    offering already reports is left as it is, whatever its state, so adopting a pack again changes
    nothing. Returns the metrics this call adopted.

    Args:
        definition_uuid (Union[Unset, UUID]):
        key (Union[Unset, str]):
        offering_uuid (Union[Unset, UUID]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        state (Union[Unset, OfferingMetricStateEnum]):
        body (AdoptPackRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['OfferingMetric']
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            definition_uuid=definition_uuid,
            key=key,
            offering_uuid=offering_uuid,
            page=page,
            page_size=page_size,
            state=state,
        )
    ).parsed
