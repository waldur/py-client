from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.resolved_software_module import ResolvedSoftwareModule
from ...models.software_module_resolve_request import SoftwareModuleResolveRequest
from ...types import Response


def _get_kwargs(
    *,
    body: SoftwareModuleResolveRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/marketplace-software-versions/resolve/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> list["ResolvedSoftwareModule"]:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ResolvedSoftwareModule.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[list["ResolvedSoftwareModule"]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SoftwareModuleResolveRequest,
) -> Response[list["ResolvedSoftwareModule"]]:
    """Resolve software module names against an offering's catalogs

     For each module name (Name/Version, e.g. GROMACS/2024.1-foss-2023b), returns the matching version
    among the software catalogs linked to the offering: matched on package name and module_version,
    falling back to version. Extension packages are not matched. When several versions match, an exact
    module_version match wins, then a version without a module_version, then one with a target for
    build, then the newest catalog. With build, the target whose location is or ends with it is returned
    too. Names without a match come back with version null. At most 200 modules per request; duplicates
    are returned once. A read-only lookup: it is a POST only because that many module names do not fit
    in a URL.

    Args:
        body (SoftwareModuleResolveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['ResolvedSoftwareModule']]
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
    body: SoftwareModuleResolveRequest,
) -> list["ResolvedSoftwareModule"]:
    """Resolve software module names against an offering's catalogs

     For each module name (Name/Version, e.g. GROMACS/2024.1-foss-2023b), returns the matching version
    among the software catalogs linked to the offering: matched on package name and module_version,
    falling back to version. Extension packages are not matched. When several versions match, an exact
    module_version match wins, then a version without a module_version, then one with a target for
    build, then the newest catalog. With build, the target whose location is or ends with it is returned
    too. Names without a match come back with version null. At most 200 modules per request; duplicates
    are returned once. A read-only lookup: it is a POST only because that many module names do not fit
    in a URL.

    Args:
        body (SoftwareModuleResolveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ResolvedSoftwareModule']
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SoftwareModuleResolveRequest,
) -> Response[list["ResolvedSoftwareModule"]]:
    """Resolve software module names against an offering's catalogs

     For each module name (Name/Version, e.g. GROMACS/2024.1-foss-2023b), returns the matching version
    among the software catalogs linked to the offering: matched on package name and module_version,
    falling back to version. Extension packages are not matched. When several versions match, an exact
    module_version match wins, then a version without a module_version, then one with a target for
    build, then the newest catalog. With build, the target whose location is or ends with it is returned
    too. Names without a match come back with version null. At most 200 modules per request; duplicates
    are returned once. A read-only lookup: it is a POST only because that many module names do not fit
    in a URL.

    Args:
        body (SoftwareModuleResolveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[list['ResolvedSoftwareModule']]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SoftwareModuleResolveRequest,
) -> list["ResolvedSoftwareModule"]:
    """Resolve software module names against an offering's catalogs

     For each module name (Name/Version, e.g. GROMACS/2024.1-foss-2023b), returns the matching version
    among the software catalogs linked to the offering: matched on package name and module_version,
    falling back to version. Extension packages are not matched. When several versions match, an exact
    module_version match wins, then a version without a module_version, then one with a target for
    build, then the newest catalog. With build, the target whose location is or ends with it is returned
    too. Names without a match come back with version null. At most 200 modules per request; duplicates
    are returned once. A read-only lookup: it is a POST only because that many module names do not fit
    in a URL.

    Args:
        body (SoftwareModuleResolveRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        list['ResolvedSoftwareModule']
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
