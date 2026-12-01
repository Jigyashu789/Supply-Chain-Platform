import math
import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import InventoryItem  # noqa: E402
from solvers import InventoryOptimizer, service_level_z  # noqa: E402


def make_item(**overrides):
    data = dict(
        id="sku-1", name="Widget", current_stock=40, lead_time_days=4,
        daily_demand_mean=10.0, daily_demand_std=3.0,
        holding_cost=2.0, stockout_cost=10.0,
    )
    data.update(overrides)
    return InventoryItem(**data)


@pytest.mark.parametrize("level,expected", [(0.90, 1.2816), (0.95, 1.6449), (0.99, 2.3263)])
def test_service_level_z(level, expected):
    assert service_level_z(level) == pytest.approx(expected, abs=1e-3)


@pytest.mark.parametrize("bad", [0, 1, 1.5, -0.1])
def test_service_level_z_rejects_out_of_range(bad):
    with pytest.raises(ValueError):
        service_level_z(bad)


def test_reorder_point_and_eoq():
    rec = InventoryOptimizer().optimize([make_item()], 0.95)[0]
    # SS = ceil(1.645 * 3 * sqrt(4)) = ceil(9.87) = 10
    assert rec.safety_stock == 10
    # ROP = ceil(10 * 4 + 10) = 50
    assert rec.reorder_point == 50
    # EOQ = sqrt(2 * 3650 * 50 / 2) = 427.2 -> 427
    assert rec.order_quantity == int(math.sqrt(2 * 3650 * 50 / 2))
    assert rec.item_id == "sku-1"


def test_higher_service_level_needs_more_safety_stock():
    opt = InventoryOptimizer()
    low = opt.optimize([make_item()], 0.90)[0]
    high = opt.optimize([make_item()], 0.99)[0]
    assert high.safety_stock > low.safety_stock


def test_zero_holding_cost_falls_back_to_monthly_order():
    rec = InventoryOptimizer().optimize([make_item(holding_cost=0.0)], 0.95)[0]
    assert rec.order_quantity == int(3650 / 12)
