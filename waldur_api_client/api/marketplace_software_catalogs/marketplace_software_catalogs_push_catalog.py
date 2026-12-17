from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.software_catalog_push_request import SoftwareCatalogPushRequest
from ...models.software_catalog_push_response import SoftwareCatalogPushResponse
from ...types import Response


def _get_kwargs(
    *,
    body: SoftwareCatalogPushRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/marketplace-software-catalogs/push_catalog/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> SoftwareCatalogPushResponse:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 202:
        response_202 = SoftwareCatalogPushResponse.from_dict(response.json())

        return response_202
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[SoftwareCatalogPushResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SoftwareCatalogPushRequest,
) -> Response[SoftwareCatalogPushResponse]:
    """Push a software catalog

     Creates or updates the catalog identified by name, version and type, within the organization of the
    offering named by offering_uuid (or among catalogs with no owner, for a staff push without one),
    from a payload of packages, versions and targets. The payload is validated, then loaded by a Celery
    task: the response is 202 and the outcome is reported in the catalog's last_update_attempt,
    last_successful_update and update_errors. With sync, packages, versions and targets absent from the
    payload are deleted. With offering_uuid, the catalog is linked to the offering; with
    tracks_installation as well, the link's installation tracking and the installed state of the pushed
    versions are written in the same transaction as the load. Staff, or anyone holding
    SOFTWARE_CATALOG.PUSH on the offering named by offering_uuid, its organization or its service
    provider; anyone but staff must name one. A push that creates a catalog makes the offering's
    organization its owner, so two organizations' catalogs of the same name are separate. Anyone but
    staff may create at most SOFTWARE_CATALOG_PUSH_MAX_CATALOGS catalogs per organization. The name,
    version and type of a catalog an upstream loader manages (EESSI, Spack, under any name) cannot be
    pushed.

    Args:
        body (SoftwareCatalogPushRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SoftwareCatalogPushResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: SoftwareCatalogPushRequest,
) -> SoftwareCatalogPushResponse:
    """Push a software catalog

     Creates or updates the catalog identified by name, version and type, within the organization of the
    offering named by offering_uuid (or among catalogs with no owner, for a staff push without one),
    from a payload of packages, versions and targets. The payload is validated, then loaded by a Celery
    task: the response is 202 and the outcome is reported in the catalog's last_update_attempt,
    last_successful_update and update_errors. With sync, packages, versions and targets absent from the
    payload are deleted. With offering_uuid, the catalog is linked to the offering; with
    tracks_installation as well, the link's installation tracking and the installed state of the pushed
    versions are written in the same transaction as the load. Staff, or anyone holding
    SOFTWARE_CATALOG.PUSH on the offering named by offering_uuid, its organization or its service
    provider; anyone but staff must name one. A push that creates a catalog makes the offering's
    organization its owner, so two organizations' catalogs of the same name are separate. Anyone but
    staff may create at most SOFTWARE_CATALOG_PUSH_MAX_CATALOGS catalogs per organization. The name,
    version and type of a catalog an upstream loader manages (EESSI, Spack, under any name) cannot be
    pushed.

    Args:
        body (SoftwareCatalogPushRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SoftwareCatalogPushResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SoftwareCatalogPushRequest,
) -> Response[SoftwareCatalogPushResponse]:
    """Push a software catalog

     Creates or updates the catalog identified by name, version and type, within the organization of the
    offering named by offering_uuid (or among catalogs with no owner, for a staff push without one),
    from a payload of packages, versions and targets. The payload is validated, then loaded by a Celery
    task: the response is 202 and the outcome is reported in the catalog's last_update_attempt,
    last_successful_update and update_errors. With sync, packages, versions and targets absent from the
    payload are deleted. With offering_uuid, the catalog is linked to the offering; with
    tracks_installation as well, the link's installation tracking and the installed state of the pushed
    versions are written in the same transaction as the load. Staff, or anyone holding
    SOFTWARE_CATALOG.PUSH on the offering named by offering_uuid, its organization or its service
    provider; anyone but staff must name one. A push that creates a catalog makes the offering's
    organization its owner, so two organizations' catalogs of the same name are separate. Anyone but
    staff may create at most SOFTWARE_CATALOG_PUSH_MAX_CATALOGS catalogs per organization. The name,
    version and type of a catalog an upstream loader manages (EESSI, Spack, under any name) cannot be
    pushed.

    Args:
        body (SoftwareCatalogPushRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SoftwareCatalogPushResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SoftwareCatalogPushRequest,
) -> SoftwareCatalogPushResponse:
    """Push a software catalog

     Creates or updates the catalog identified by name, version and type, within the organization of the
    offering named by offering_uuid (or among catalogs with no owner, for a staff push without one),
    from a payload of packages, versions and targets. The payload is validated, then loaded by a Celery
    task: the response is 202 and the outcome is reported in the catalog's last_update_attempt,
    last_successful_update and update_errors. With sync, packages, versions and targets absent from the
    payload are deleted. With offering_uuid, the catalog is linked to the offering; with
    tracks_installation as well, the link's installation tracking and the installed state of the pushed
    versions are written in the same transaction as the load. Staff, or anyone holding
    SOFTWARE_CATALOG.PUSH on the offering named by offering_uuid, its organization or its service
    provider; anyone but staff must name one. A push that creates a catalog makes the offering's
    organization its owner, so two organizations' catalogs of the same name are separate. Anyone but
    staff may create at most SOFTWARE_CATALOG_PUSH_MAX_CATALOGS catalogs per organization. The name,
    version and type of a catalog an upstream loader manages (EESSI, Spack, under any name) cannot be
    pushed.

    Args:
        body (SoftwareCatalogPushRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SoftwareCatalogPushResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
