from http import HTTPStatus
from typing import Any, Union
from uuid import UUID

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.apply_call_template_request import ApplyCallTemplateRequest
from ...models.apply_call_template_response import ApplyCallTemplateResponse
from ...types import Response


def _get_kwargs(
    uuid: UUID,
    *,
    body: ApplyCallTemplateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-protected-calls/{uuid}/apply_template/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> ApplyCallTemplateResponse:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = ApplyCallTemplateResponse.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[ApplyCallTemplateResponse]:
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
    body: ApplyCallTemplateRequest,
) -> Response[ApplyCallTemplateResponse]:
    """Replace the call's workflow with a template's

     Replace the call's evaluator roles, workflow steps, their notification rules and the steps' forms
    with those of a call template, as creating a call from it does. The call's settings, rounds,
    offerings, documents, application form and team stay; the settings that differ from the template's
    are listed. A round's own dates stay for the steps the template has too. A form replaced is deleted
    when it was the call's own, nothing else uses it and it holds no answers. Refused on an archived
    call, once the call has any proposal, drafts included, and when an active call could not run with
    the template. Throttled per user together with imports.

    Args:
        uuid (UUID):
        body (ApplyCallTemplateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplyCallTemplateResponse]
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
    body: ApplyCallTemplateRequest,
) -> ApplyCallTemplateResponse:
    """Replace the call's workflow with a template's

     Replace the call's evaluator roles, workflow steps, their notification rules and the steps' forms
    with those of a call template, as creating a call from it does. The call's settings, rounds,
    offerings, documents, application form and team stay; the settings that differ from the template's
    are listed. A round's own dates stay for the steps the template has too. A form replaced is deleted
    when it was the call's own, nothing else uses it and it holds no answers. Refused on an archived
    call, once the call has any proposal, drafts included, and when an active call could not run with
    the template. Throttled per user together with imports.

    Args:
        uuid (UUID):
        body (ApplyCallTemplateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplyCallTemplateResponse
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
    body: ApplyCallTemplateRequest,
) -> Response[ApplyCallTemplateResponse]:
    """Replace the call's workflow with a template's

     Replace the call's evaluator roles, workflow steps, their notification rules and the steps' forms
    with those of a call template, as creating a call from it does. The call's settings, rounds,
    offerings, documents, application form and team stay; the settings that differ from the template's
    are listed. A round's own dates stay for the steps the template has too. A form replaced is deleted
    when it was the call's own, nothing else uses it and it holds no answers. Refused on an archived
    call, once the call has any proposal, drafts included, and when an active call could not run with
    the template. Throttled per user together with imports.

    Args:
        uuid (UUID):
        body (ApplyCallTemplateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApplyCallTemplateResponse]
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
    body: ApplyCallTemplateRequest,
) -> ApplyCallTemplateResponse:
    """Replace the call's workflow with a template's

     Replace the call's evaluator roles, workflow steps, their notification rules and the steps' forms
    with those of a call template, as creating a call from it does. The call's settings, rounds,
    offerings, documents, application form and team stay; the settings that differ from the template's
    are listed. A round's own dates stay for the steps the template has too. A form replaced is deleted
    when it was the call's own, nothing else uses it and it holds no answers. Refused on an archived
    call, once the call has any proposal, drafts included, and when an active call could not run with
    the template. Throttled per user together with imports.

    Args:
        uuid (UUID):
        body (ApplyCallTemplateRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApplyCallTemplateResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            client=client,
            body=body,
        )
    ).parsed
