import os

package_root = os.path.dirname(os.path.abspath(__file__))

if not os.environ.get("VLABENCH_ROOT"):
    os.environ["VLABENCH_ROOT"] = package_root


def get_asset_root() -> str:
    """Return the external asset root (obj/, scenes/), falling back to $VLABENCH_ROOT/assets."""
    return os.environ.get("VLABENCH_ASSET_ROOT") or os.path.join(
        os.environ.get("VLABENCH_ROOT") or package_root, "assets"
    )
