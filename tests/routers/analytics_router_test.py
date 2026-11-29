from fastapi import status
import pytest

# calculate_project_profit

@pytest.mark.anyio
@pytest.mark.integration
async def test_calculate_project_profit_success(
  integ_analytics_router,
  registered_project_obj
):
  result = await integ_analytics_router.get(
    f"/projects/{registered_project_obj.id}/analytics"
  )

  data = result.json()

  assert result.status_code == status.HTTP_200_OK
  assert data["profit"]