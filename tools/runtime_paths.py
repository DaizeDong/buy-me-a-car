"""Resolve real purchase records by layout address through the installed fleet_guards resolver.

layout.json is the only definition of where records live: code names an address and the tree
decides the path. There is no in-repository fallback. The runtime runs no git or gh subprocess and
does not query repository visibility; PRIVATE publication of the companion is enforced at commit
time by the .githooks shims.

    python tools/runtime_paths.py                                   # companion status
    python tools/runtime_paths.py cycle-criteria cycle=<id> revision=r1 --write
    python tools/runtime_paths.py cycle-captures cycle=<id> --sub listings/vdp-1.html --write
"""
from __future__ import annotations

import argparse
import ntpath
import os
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL = 'buy-me-a-car'
INSTALL = 'fleet_guards is not installed. Run: pip install -e "$(git config --get fleet.guards)"'


class DataBoundaryError(RuntimeError):
    """A real record destination is not a place layout.json declares in the private companion."""


def _layout():
    try:
        from fleet_guards.runtime import layout, layout_module
    except ImportError as exc:
        raise ImportError(INSTALL) from exc
    errors = (layout_module().LayoutError, layout_module().BranchError, OSError)
    try:
        return layout(source_root=REPO_ROOT), errors
    except errors as exc:
        raise DataBoundaryError(str(exc)) from exc


def _inside(path: Path, root: Path) -> bool:
    try:
        path.resolve().relative_to(root.resolve())
        return True
    except ValueError:
        return False


def companion_root(*, required: bool = False) -> Path | None:
    """The PRIVATE companion root, or None when uninitialized and not required."""
    lay, errors = _layout()
    try:
        root = lay.companion_root(required=required)
    except errors as exc:
        raise DataBoundaryError(f'{exc}. Clone a PRIVATE {SKILL}-config companion and set BUY_ME_A_CAR_CONFIG.') from exc
    if root is None:
        return None
    root = Path(root).resolve()
    if _inside(root, REPO_ROOT) or _inside(REPO_ROOT, root):
        raise DataBoundaryError('DATA requires a separate PRIVATE companion.')
    return root


def node_path(address: str, *, write: bool = False, sub: str | None = None, **params) -> Path | None:
    """The path of a layout address. Reads return None without a companion; writes require one,
    refuse owner-written nodes and create the parent directory."""
    lay, errors = _layout()
    if companion_root(required=write) is None:
        return None
    try:
        if write:
            return lay.write_path(address, sub=sub, **params)
        return lay.path(address, sub=sub, **params)
    except errors as exc:
        raise DataBoundaryError(str(exc)) from exc


def _relative_path(value: str | Path) -> Path:
    raw = str(value)
    normalized = raw.replace('\\', '/')
    parts = normalized.split('/')
    if (not raw or '\x00' in raw or ntpath.splitdrive(raw)[0]
            or normalized.startswith('/') or ':' in normalized
            or any(part.lower() in ('', '.', '..', '.git')
                   or part.endswith((' ', '.')) for part in parts)):
        raise DataBoundaryError('DATA path must be a nonempty relative path without traversal, drive, or .git components.')
    return Path(*parts)


def _owned(target: Path, *, for_write: bool) -> Path:
    """Route a concrete path through the node that owns it; an undeclared place is refused."""
    lay, errors = _layout()
    found = lay.owner(target)
    if found is None:
        raise DataBoundaryError('Not a place layout.json declares; resolve records by address (see DATA.md).')
    address, params, rest = found
    try:
        if for_write:
            return lay.write_path(address, sub=rest, **params)
        return lay.path(address, sub=rest, **params)
    except errors as exc:
        raise DataBoundaryError(str(exc)) from exc


def data_path(relative: str | Path, *, for_write: bool = False) -> Path | None:
    """A path relative to the companion's data/ directory, checked against layout.json."""
    relative = _relative_path(relative)
    root = companion_root(required=for_write)
    if root is None:
        return None
    return _owned(root / 'data' / relative, for_write=for_write)


def _expand_windows_short_path(path: Path) -> Path:
    """Expand 8.3 names without resolving junctions; preserve nonexistent tails."""
    if os.name != 'nt':
        return path
    import ctypes

    kernel = ctypes.WinDLL('kernel32', use_last_error=True)
    get_long = kernel.GetLongPathNameW
    get_long.argtypes = [ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_uint]
    get_long.restype = ctypes.c_uint
    buffer = ctypes.create_unicode_buffer(32768)
    candidate, suffix = path, []
    while True:
        length = get_long(str(candidate), buffer, len(buffer))
        if 0 < length < len(buffer):
            return Path(buffer.value).joinpath(*reversed(suffix))
        if (length or ctypes.get_last_error() not in (2, 3)
                or candidate.parent == candidate):
            raise DataBoundaryError('Cannot normalize Windows DATA path spelling.')
        suffix.append(candidate.name)
        candidate = candidate.parent


def validate_data_path(path: str | Path, *, for_write: bool = False) -> Path:
    """An absolute companion path or a data-relative one, checked against layout.json."""
    supplied = Path(path).expanduser()
    if not supplied.is_absolute():
        return data_path(supplied, for_write=True) if for_write else _require(data_path(supplied))
    _relative_path(Path(*supplied.parts[1:]))
    base = companion_root(required=True) / 'data'
    try:
        relative = _expand_windows_short_path(supplied).relative_to(base)
    except ValueError as exc:
        raise DataBoundaryError('Live input/output must be inside the private companion data directory.') from exc
    return _owned(base / _relative_path(relative), for_write=for_write)


def _require(path):
    if path is None:
        raise DataBoundaryError('Uninitialized: set BUY_ME_A_CAR_CONFIG to a PRIVATE buy-me-a-car-config companion.')
    return path


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('address', nargs='?', help='layout.json node address, such as cycle-criteria')
    parser.add_argument('params', nargs='*', help='name=value for each parameter of the address')
    parser.add_argument('--sub', help='relative path inside a tree node')
    parser.add_argument('--write', action='store_true', help='require the companion and create the parent directory')
    args = parser.parse_args(argv)
    try:
        root = companion_root(required=args.write)
        if root is None:
            print('UNINITIALIZED: no private purchase data; initialize a private companion before writing.')
            return 0
        print(f'PRIVATE companion: {root}', file=sys.stderr)
        if not args.address:
            print(root)
            return 0
        params = {}
        for pair in args.params:
            name, sep, value = pair.partition('=')
            if not sep:
                raise DataBoundaryError(f'parameter {pair!r} is not name=value')
            params[name] = value
        print(node_path(args.address, write=args.write, sub=args.sub, **params))
        return 0
    except DataBoundaryError as exc:
        print(f'DATA boundary error: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
