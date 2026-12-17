from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dr_gate import DRGate
from ...models.dr_gate_kind_enum import DRGateKindEnum
from ...models.dr_gate_operation_enum import DRGateOperationEnum
from ...models.dr_gate_reorder_request import DRGateReorderRequest
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: DRGateReorderRequest,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    params: dict[str, Any] = {}

    json_environment_uuid: Union[Unset, str] = UNSET
    if not isinstance(environment_uuid, Unset):
        json_environment_uuid = str(environment_uuid)
    params["environment_uuid"] = json_environment_uuid

    json_kind: Union[Unset, list[str]] = UNSET
    if not isinstance(kind, Unset):
        json_kind = []
        for kind_item_data in kind:
            kind_item = kind_item_data.value
            json_kind.append(kind_item)

    params["kind"] = json_kind

    json_operation: Union[Unset, list[str]] = UNSET
    if not isinstance(operation, Unset):
        json_operation = []
        for operation_item_data in operation:
            operation_item = operation_item_data.value
            json_operation.append(operation_item)

    params["operation"] = json_operation

    params["page"] = page

    params["page_size"] = page_size

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/infosystem-dr-gates/reorder/",
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> list["DRGate"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = DRGate.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["DRGate"]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: DRGateReorderRequest,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> Response[list["DRGate"]]:
    """Set the order of an infosystem's gates; within a position a
    recovery passes them in this order.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        body (DRGateReorderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['DRGate']]
    """

    kwargs = _get_kwargs(
        body=body,
        environment_uuid=environment_uuid,
        kind=kind,
        operation=operation,
        page=page,
        page_size=page_size,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: DRGateReorderRequest,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> list["DRGate"]:
    """Set the order of an infosystem's gates; within a position a
    recovery passes them in this order.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        body (DRGateReorderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['DRGate']
    """

    return sync_detailed(
        client=client,
        body=body,
        environment_uuid=environment_uuid,
        kind=kind,
        operation=operation,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: DRGateReorderRequest,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> Response[list["DRGate"]]:
    """Set the order of an infosystem's gates; within a position a
    recovery passes them in this order.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        body (DRGateReorderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['DRGate']]
    """

    kwargs = _get_kwargs(
        body=body,
        environment_uuid=environment_uuid,
        kind=kind,
        operation=operation,
        page=page,
        page_size=page_size,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: DRGateReorderRequest,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> list["DRGate"]:
    """Set the order of an infosystem's gates; within a position a
    recovery passes them in this order.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):
        body (DRGateReorderRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['DRGate']
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            environment_uuid=environment_uuid,
            kind=kind,
            operation=operation,
            page=page,
            page_size=page_size,
        )
    ).parsed
