import pytest
import web.mergedcell as mod

CASES = [
    ("mct_row_max_height", (1,)),
    ("mct_sort_group", (1,)),
    ("mct_cross_viewport_render", (1,)),
    ("mct_edit_target", (1,)),
    ("mct_span_visible", (1,)),
    ("mct_border_segment", (1,)),
    ("load_mergedcell", (1,)),
    ("build_mergedcell", (1,)),
    ("render_mergedcell", (1,)),
    ("validate_mergedcell", (1,)),
    ("metrics_mergedcell", (1,)),
    ("audit_mergedcell", (1,)),
    ("fallback_mergedcell", (1,)),
    ("determinism_mergedcell", (1,)),
    ("replay_mergedcell", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
