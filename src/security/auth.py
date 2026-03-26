from langgraph_sdk import Auth

auth = Auth()


@auth.authenticate
async def get_current_user(
    authorization: str | None,
) -> Auth.types.MinimalUserDict:
    """Allow all requests for local self-hosted deployment."""
    return {
        "identity": "local-user",
    }
