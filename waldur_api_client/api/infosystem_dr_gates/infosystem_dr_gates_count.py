from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dr_gate_kind_enum import DRGateKindEnum
from ...models.dr_gate_operation_enum import DRGateOperationEnum
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> dict[str, Any]:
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
        "method": "head",
        "url": "/api/infosystem-dr-gates/",
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> int:
    if response.status_code == HTTPStatus.OK:
        try:
            return int(response.headers["x-result-count"])
        except KeyError:
            raise errors.UnexpectedStatus(
                response.status_code,
                b"Expected 'X-Result-Count' header for HEAD request, but it was not found.",
                response.url,
            )
        except ValueError:
            count_val = response.headers.get("x-result-count")
            msg = f"Expected 'X-Result-Count' header to be an integer, but got '{count_val}'."
            raise errors.UnexpectedStatus(response.status_code, msg.encode(), response.url)
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[int]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> Response[int]:
    """Get number of items in the collection matching the request parameters.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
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
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> int:
    """Get number of items in the collection matching the request parameters.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return sync_detailed(
        client=client,
        environment_uuid=environment_uuid,
        kind=kind,
        operation=operation,
        page=page,
        page_size=page_size,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> Response[int]:
    """Get number of items in the collection matching the request parameters.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[int]
    """

    kwargs = _get_kwargs(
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
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> int:
    """Get number of items in the collection matching the request parameters.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):
        page (Union[Unset, int]):
        page_size (Union[Unset, int]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        int
    """

    return (
        await asyncio_detailed(
            client=client,
            environment_uuid=environment_uuid,
            kind=kind,
            operation=operation,
            page=page,
            page_size=page_size,
        )
    ).parsed
