from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dr_gate import DRGate
from ...models.dr_gate_kind_enum import DRGateKindEnum
from ...models.dr_gate_operation_enum import DRGateOperationEnum
from ...types import UNSET, Response, Unset
from ...utils import parse_link_header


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
        "method": "get",
        "url": "/api/infosystem-dr-gates/",
        "params": params,
    }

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
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
    page: Union[Unset, int] = UNSET,
    page_size: Union[Unset, int] = UNSET,
) -> Response[list["DRGate"]]:
    """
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
        Response[list['DRGate']]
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
) -> list["DRGate"]:
    """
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
        list['DRGate']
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
) -> Response[list["DRGate"]]:
    """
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
        Response[list['DRGate']]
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
) -> list["DRGate"]:
    """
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
        list['DRGate']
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


def sync_all(
    *,
    client: AuthenticatedClient,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
) -> list["DRGate"]:
    """Get All Pages

     Fetch all pages of paginated results. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['DRGate']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[DRGate] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        environment_uuid=environment_uuid,
        kind=kind,
        operation=operation,
    )

    # Set page_size to maximum
    if "params" not in kwargs:
        kwargs["params"] = {}
    kwargs["params"]["page_size"] = 100

    # Make initial request
    response = client.get_httpx_client().request(**kwargs)
    parsed_response = _parse_response(client=client, response=response)

    if parsed_response:
        all_results.extend(parsed_response)

    # Follow pagination links
    while True:
        link_header = response.headers.get("Link", "")
        links = parse_link_header(link_header)

        if "next" not in links:
            break

        # Extract page number from next URL
        next_url = links["next"]
        parsed_url = urlparse(next_url)
        next_params = parse_qs(parsed_url.query)

        if "page" not in next_params:
            break

        # Update only the page parameter, keep all other params
        page_number = next_params["page"][0]
        kwargs["params"]["page"] = page_number

        # Fetch next page
        response = client.get_httpx_client().request(**kwargs)
        parsed_response = _parse_response(client=client, response=response)

        if parsed_response:
            all_results.extend(parsed_response)

    return all_results


async def asyncio_all(
    *,
    client: AuthenticatedClient,
    environment_uuid: Union[Unset, UUID] = UNSET,
    kind: Union[Unset, list[DRGateKindEnum]] = UNSET,
    operation: Union[Unset, list[DRGateOperationEnum]] = UNSET,
) -> list["DRGate"]:
    """Get All Pages (Async)

     Fetch all pages of paginated results asynchronously. This function automatically handles pagination
     by following the 'next' link in the Link header until all results are retrieved.

     Note: page_size will be set to 100 (the maximum allowed) automatically.

    Args:
        environment_uuid (Union[Unset, UUID]):
        kind (Union[Unset, list[DRGateKindEnum]]):
        operation (Union[Unset, list[DRGateOperationEnum]]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['DRGate']: Combined results from all pages
    """
    from urllib.parse import parse_qs, urlparse

    all_results: list[DRGate] = []

    # Get initial request kwargs
    kwargs = _get_kwargs(
        environment_uuid=environment_uuid,
        kind=kind,
        operation=operation,
    )

    # Set page_size to maximum
    if "params" not in kwargs:
        kwargs["params"] = {}
    kwargs["params"]["page_size"] = 100

    # Make initial request
    response = await client.get_async_httpx_client().request(**kwargs)
    parsed_response = _parse_response(client=client, response=response)

    if parsed_response:
        all_results.extend(parsed_response)

    # Follow pagination links
    while True:
        link_header = response.headers.get("Link", "")
        links = parse_link_header(link_header)

        if "next" not in links:
            break

        # Extract page number from next URL
        next_url = links["next"]
        parsed_url = urlparse(next_url)
        next_params = parse_qs(parsed_url.query)

        if "page" not in next_params:
            break

        # Update only the page parameter, keep all other params
        page_number = next_params["page"][0]
        kwargs["params"]["page"] = page_number

        # Fetch next page
        response = await client.get_async_httpx_client().request(**kwargs)
        parsed_response = _parse_response(client=client, response=response)

        if parsed_response:
            all_results.extend(parsed_response)

    return all_results
