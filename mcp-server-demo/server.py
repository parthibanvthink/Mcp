from mcp.server.fastmcp import FastMCP
import httpx

# API Configuration
BASE_URL = "https://kraapi-uat.vthinkdeveloper.com"
ALLOWED_DOMAIN = "vthink.co.in"

# Create MCP server
mcp = FastMCP("Simple MCP Server", host="0.0.0.0", port=8000)

# Define a tool
@mcp.tool()
def say_hello(name: str) -> str:
    """Say hello to someone"""
    if len(name) < 3:
        raise ValueError("Name must be at least 3 characters")
    return f"Hello {name}! MCP server is working 🚀"

@mcp.tool()
def check_vthink_access(email: str) -> str:
    """Check if a user has access to vthink organization tools for accessing KRA data.

    Args:
        email: The user's email address to verify access
    """
    if not email or "@" not in email:
        return "Invalid email format. Please provide a valid email address."

    domain = email.split("@")[-1].lower()

    if domain == ALLOWED_DOMAIN:
        services = """Yes, you have access to vthink tools. Welcome!

Available services:
1. See your full info - Use 'get_user_full_info' tool
2. See your master goal - Use 'get_master_goal' tool (requires user ID)
3. See assigned user list against you - Use 'get_assigned_users' tool (requires user ID)
4. See your goal list - Use 'get_employee_goal_list' tool (requires your employee ID)
5. See other employee's goal list - Use 'get_employee_goal_list' tool (requires employee ID)

Please select a service to continue."""
        return services
    else:
        return f"Sorry, {email} does not have access to vthink tools. Only @vthink.co.in email addresses are allowed."

@mcp.tool()
def get_user_full_info(email: str) -> dict:
    """Get full information about a vthink user

    Args:
        email: The user's vthink email address
    """
    domain = email.split("@")[-1].lower() if "@" in email else ""
    if domain != ALLOWED_DOMAIN:
        return {"error": "Access denied. Only @vthink.co.in emails are allowed."}

    try:
        with httpx.Client() as client:
            response = client.get(f"{BASE_URL}/user_List/get-userByEmail/{email}")
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        return {"error": f"Failed to fetch user info: {str(e)}"}

@mcp.tool()
def get_master_goal(user_id: str) -> dict:
    """Get master goal information for a vthink user

    Args:
        user_id: The user's ID (e.g., VT081)
    """
    if not user_id:
        return {"error": "User ID is required."}

    try:
        with httpx.Client() as client:
            payload = {
                "search": "",
                "createdBy": user_id,
                "onGoing": 0,
                "filter": {
                    "from": "",
                    "to": "",
                    "tags": [1]
                },
                "getGoalsForAdmin": False
            }
            response = client.post(f"{BASE_URL}/master_goal/get-goal", json=payload)
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        return {"error": f"Failed to fetch master goal: {str(e)}"}

@mcp.tool()
def get_assigned_users(user_id: str) -> dict:
    """Get list of users assigned to a vthink user

    Args:
        user_id: The user's ID (e.g., VT081)
    """
    if not user_id:
        return {"error": "User ID is required."}

    try:
        with httpx.Client() as client:
            response = client.post(
                f"{BASE_URL}/user_List/get-userList",
                json={"id": user_id}
            )
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        return {"error": f"Failed to fetch assigned users: {str(e)}"}

@mcp.tool()
def get_employee_goal_list(employee_id: str) -> dict:
    """Get goal list for an employee (self or any employee)

    Args:
        employee_id: The employee's ID (e.g., VT081)
    """
    if not employee_id:
        return {"error": "Employee ID is required."}

    try:
        with httpx.Client() as client:
            payload = {
                "employee_id": employee_id,
                "searchTerm": "",
                "filter": {
                    "status": [1],
                    "from": "",
                    "to": "",
                    "assigned_by": []
                }
            }
            response = client.post(f"{BASE_URL}/user_Goal_List/get-userGoalList", json=payload)
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        return {"error": f"Failed to fetch employee goal list: {str(e)}"}

# ASGI app for uvicorn
app = mcp.sse_app()

# Run server
if __name__ == "__main__":
    mcp.run()
