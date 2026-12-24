from http import HTTPStatus
from io import BytesIO
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.site_agent_config_generation_request import SiteAgentConfigGenerationRequest
from ...types import File, Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: SiteAgentConfigGenerationRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/marketplace-service-providers/{uuid}/generate_site_agent_config/",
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
    body: SiteAgentConfigGenerationRequest,
) -> Response[File]:
    """Generate site agent configuration

     Generates a YAML configuration file for waldur-site-agent based on selected site agent offerings.
    The configuration includes offering details, the agent roles, event and backend settings,
    components, and optionally SLURM periodic usage policy settings. Secrets are never included: each is
    left as a placeholder (secret_format) and listed in the header; site_agent_config_secrets lists them
    as data. With configuration_source 'waldur' each offering holds only how to reach Waldur and the
    secret placeholders, and the agent reads the rest from site_agent_config.

    Args:
        uuid (UUID):
        body (SiteAgentConfigGenerationRequest):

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
    body: SiteAgentConfigGenerationRequest,
) -> File:
    """Generate site agent configuration

     Generates a YAML configuration file for waldur-site-agent based on selected site agent offerings.
    The configuration includes offering details, the agent roles, event and backend settings,
    components, and optionally SLURM periodic usage policy settings. Secrets are never included: each is
    left as a placeholder (secret_format) and listed in the header; site_agent_config_secrets lists them
    as data. With configuration_source 'waldur' each offering holds only how to reach Waldur and the
    secret placeholders, and the agent reads the rest from site_agent_config.

    Args:
        uuid (UUID):
        body (SiteAgentConfigGenerationRequest):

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
    body: SiteAgentConfigGenerationRequest,
) -> Response[File]:
    """Generate site agent configuration

     Generates a YAML configuration file for waldur-site-agent based on selected site agent offerings.
    The configuration includes offering details, the agent roles, event and backend settings,
    components, and optionally SLURM periodic usage policy settings. Secrets are never included: each is
    left as a placeholder (secret_format) and listed in the header; site_agent_config_secrets lists them
    as data. With configuration_source 'waldur' each offering holds only how to reach Waldur and the
    secret placeholders, and the agent reads the rest from site_agent_config.

    Args:
        uuid (UUID):
        body (SiteAgentConfigGenerationRequest):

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
    body: SiteAgentConfigGenerationRequest,
) -> File:
    """Generate site agent configuration

     Generates a YAML configuration file for waldur-site-agent based on selected site agent offerings.
    The configuration includes offering details, the agent roles, event and backend settings,
    components, and optionally SLURM periodic usage policy settings. Secrets are never included: each is
    left as a placeholder (secret_format) and listed in the header; site_agent_config_secrets lists them
    as data. With configuration_source 'waldur' each offering holds only how to reach Waldur and the
    secret placeholders, and the agent reads the rest from site_agent_config.

    Args:
        uuid (UUID):
        body (SiteAgentConfigGenerationRequest):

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
