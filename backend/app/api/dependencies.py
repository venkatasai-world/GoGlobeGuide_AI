from fastapi import Header, HTTPException

# Example dependency
async def verify_token(x_token: str = Header(default="")):
    # If there is authentication in the future, implement here
    pass
