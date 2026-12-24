from http import HTTPStatus
from io import BytesIO
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cost_plan_request_request import CostPlanRequestRequest
from ...types import File, Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: CostPlanRequestRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/infosystem-templates/{uuid}/cost_plan_pdf/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> File:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = File(payload=BytesIO(response.content))

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> Response[File]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: CostPlanRequestRequest,
) -> Response[File]:
    """The template's cost plan as PDF: each function on the offering chosen for it, priced a month in
    test, staging and production. Every figure is priced again from the request, as quote prices it.

    Args:
        uuid (UUID):
        body (CostPlanRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: CostPlanRequestRequest,
) -> File:
    """The template's cost plan as PDF: each function on the offering chosen for it, priced a month in
    test, staging and production. Every figure is priced again from the request, as quote prices it.

    Args:
        uuid (UUID):
        body (CostPlanRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return sync_detailed(
        uuid=uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: CostPlanRequestRequest,
) -> Response[File]:
    """The template's cost plan as PDF: each function on the offering chosen for it, priced a month in
    test, staging and production. Every figure is priced again from the request, as quote prices it.

    Args:
        uuid (UUID):
        body (CostPlanRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[File]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: UUID,
    *,
    client: AuthenticatedClient,
    body: CostPlanRequestRequest,
) -> File:
    """The template's cost plan as PDF: each function on the offering chosen for it, priced a month in
    test, staging and production. Every figure is priced again from the request, as quote prices it.

    Args:
        uuid (UUID):
        body (CostPlanRequestRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        File
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
