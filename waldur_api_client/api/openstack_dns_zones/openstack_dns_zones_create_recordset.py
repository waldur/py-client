from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.open_stack_dns_record_set import OpenStackDnsRecordSet
from ...models.open_stack_dns_record_set_request import OpenStackDnsRecordSetRequest
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: OpenStackDnsRecordSetRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/openstack-dns-zones/{uuid}/create_recordset/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(*, client: Union[AuthenticatedClient, Client], response: httpx.Response) -> OpenStackDnsRecordSet:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 201:
        response_201 = OpenStackDnsRecordSet.from_dict(response.json())

        return response_201
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[OpenStackDnsRecordSet]:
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
    body: OpenStackDnsRecordSetRequest,
) -> Response[OpenStackDnsRecordSet]:
    """Create DNS recordset

     Create a recordset in the zone. The name may be fully qualified, relative to the zone (www), or @
    for the zone itself.

    Args:
        uuid (UUID):
        body (OpenStackDnsRecordSetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenStackDnsRecordSet]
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
    body: OpenStackDnsRecordSetRequest,
) -> OpenStackDnsRecordSet:
    """Create DNS recordset

     Create a recordset in the zone. The name may be fully qualified, relative to the zone (www), or @
    for the zone itself.

    Args:
        uuid (UUID):
        body (OpenStackDnsRecordSetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenStackDnsRecordSet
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
    body: OpenStackDnsRecordSetRequest,
) -> Response[OpenStackDnsRecordSet]:
    """Create DNS recordset

     Create a recordset in the zone. The name may be fully qualified, relative to the zone (www), or @
    for the zone itself.

    Args:
        uuid (UUID):
        body (OpenStackDnsRecordSetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[OpenStackDnsRecordSet]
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
    body: OpenStackDnsRecordSetRequest,
) -> OpenStackDnsRecordSet:
    """Create DNS recordset

     Create a recordset in the zone. The name may be fully qualified, relative to the zone (www), or @
    for the zone itself.

    Args:
        uuid (UUID):
        body (OpenStackDnsRecordSetRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        OpenStackDnsRecordSet
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
