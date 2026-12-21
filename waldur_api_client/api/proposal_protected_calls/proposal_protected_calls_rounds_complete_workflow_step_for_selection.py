from http import HTTPStatus
from typing import Any, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.complete_step_for_selection_request import CompleteStepForSelectionRequest
from ...models.complete_step_for_selection_response import CompleteStepForSelectionResponse
from ...types import Response


def _get_kwargs(
    uuid: str,
    obj_uuid: str,
    *,
    body: CompleteStepForSelectionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": f"/api/proposal-protected-calls/{uuid}/rounds/{obj_uuid}/complete_workflow_step_for_selection/",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> CompleteStepForSelectionResponse:
    if response.status_code == 404:
        raise errors.UnexpectedStatus(response.status_code, response.content, response.url)
    if response.status_code == 200:
        response_200 = CompleteStepForSelectionResponse.from_dict(response.json())

        return response_200
    raise errors.UnexpectedStatus(response.status_code, response.content, response.url)


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[CompleteStepForSelectionResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: CompleteStepForSelectionRequest,
) -> Response[CompleteStepForSelectionResponse]:
    """Complete an assessment -- named by step_uuid or its key, such as scientific_review -- for a
    selection of the round's proposals, and start the steps each goes on to (the response to reviews,
    say) with the deadline due_at: for these proposals alone, in place of the steps' duration and the
    round's due date for them. Without due_at the steps are due 7 calendar days from now, and lapse then
    like any other deadline, even a step that would otherwise have no deadline. Each proposal is
    completed as complete_workflow_step completes it on its page -- it must stand on the step, the
    caller must be allowed to act on it, and the step's gates must let the outcome through -- with the
    same notifications, each in its own transaction, so one refused does not undo the others. Each comes
    back decided, or refused with the reason, in the order named, as decide_workflow_steps reports them;
    of a proposal the caller may not act on only its id and the reason are told. The other proposals of
    the round stay where they are, and a later selection may be given another deadline. Only an
    assessment of the evaluation run on each proposal, not once per round, is completed this way, for at
    most 200 proposals per request.

    Args:
        uuid (str):
        obj_uuid (str):
        body (CompleteStepForSelectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompleteStepForSelectionResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: CompleteStepForSelectionRequest,
) -> CompleteStepForSelectionResponse:
    """Complete an assessment -- named by step_uuid or its key, such as scientific_review -- for a
    selection of the round's proposals, and start the steps each goes on to (the response to reviews,
    say) with the deadline due_at: for these proposals alone, in place of the steps' duration and the
    round's due date for them. Without due_at the steps are due 7 calendar days from now, and lapse then
    like any other deadline, even a step that would otherwise have no deadline. Each proposal is
    completed as complete_workflow_step completes it on its page -- it must stand on the step, the
    caller must be allowed to act on it, and the step's gates must let the outcome through -- with the
    same notifications, each in its own transaction, so one refused does not undo the others. Each comes
    back decided, or refused with the reason, in the order named, as decide_workflow_steps reports them;
    of a proposal the caller may not act on only its id and the reason are told. The other proposals of
    the round stay where they are, and a later selection may be given another deadline. Only an
    assessment of the evaluation run on each proposal, not once per round, is completed this way, for at
    most 200 proposals per request.

    Args:
        uuid (str):
        obj_uuid (str):
        body (CompleteStepForSelectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompleteStepForSelectionResponse
    """

    return sync_detailed(
        uuid=uuid,
        obj_uuid=obj_uuid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: CompleteStepForSelectionRequest,
) -> Response[CompleteStepForSelectionResponse]:
    """Complete an assessment -- named by step_uuid or its key, such as scientific_review -- for a
    selection of the round's proposals, and start the steps each goes on to (the response to reviews,
    say) with the deadline due_at: for these proposals alone, in place of the steps' duration and the
    round's due date for them. Without due_at the steps are due 7 calendar days from now, and lapse then
    like any other deadline, even a step that would otherwise have no deadline. Each proposal is
    completed as complete_workflow_step completes it on its page -- it must stand on the step, the
    caller must be allowed to act on it, and the step's gates must let the outcome through -- with the
    same notifications, each in its own transaction, so one refused does not undo the others. Each comes
    back decided, or refused with the reason, in the order named, as decide_workflow_steps reports them;
    of a proposal the caller may not act on only its id and the reason are told. The other proposals of
    the round stay where they are, and a later selection may be given another deadline. Only an
    assessment of the evaluation run on each proposal, not once per round, is completed this way, for at
    most 200 proposals per request.

    Args:
        uuid (str):
        obj_uuid (str):
        body (CompleteStepForSelectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CompleteStepForSelectionResponse]
    """

    kwargs = _get_kwargs(
        uuid=uuid,
        obj_uuid=obj_uuid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    uuid: str,
    obj_uuid: str,
    *,
    client: AuthenticatedClient,
    body: CompleteStepForSelectionRequest,
) -> CompleteStepForSelectionResponse:
    """Complete an assessment -- named by step_uuid or its key, such as scientific_review -- for a
    selection of the round's proposals, and start the steps each goes on to (the response to reviews,
    say) with the deadline due_at: for these proposals alone, in place of the steps' duration and the
    round's due date for them. Without due_at the steps are due 7 calendar days from now, and lapse then
    like any other deadline, even a step that would otherwise have no deadline. Each proposal is
    completed as complete_workflow_step completes it on its page -- it must stand on the step, the
    caller must be allowed to act on it, and the step's gates must let the outcome through -- with the
    same notifications, each in its own transaction, so one refused does not undo the others. Each comes
    back decided, or refused with the reason, in the order named, as decide_workflow_steps reports them;
    of a proposal the caller may not act on only its id and the reason are told. The other proposals of
    the round stay where they are, and a later selection may be given another deadline. Only an
    assessment of the evaluation run on each proposal, not once per round, is completed this way, for at
    most 200 proposals per request.

    Args:
        uuid (str):
        obj_uuid (str):
        body (CompleteStepForSelectionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CompleteStepForSelectionResponse
    """

    return (
        await asyncio_detailed(
            uuid=uuid,
            obj_uuid=obj_uuid,
            client=client,
            body=body,
        )
    ).parsed
