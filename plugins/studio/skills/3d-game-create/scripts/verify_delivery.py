"""Read-only web/native delivery checks. Python 3.10+, standard library only."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import stat
import zipfile


def normal_name(name: str) -> str:
    if not isinstance(name, str) or not name or '\\' in name:
        raise ValueError('Invalid archive/relative path')
    path = PurePosixPath(name)
    if path.is_absolute() or '..' in path.parts or ':' in name or str(path) != name:
        raise ValueError('Unsafe or noncanonical relative path: ' + name)
    return name


def source_file(root: Path, name: str) -> Path:
    name = normal_name(name)
    result = root.joinpath(*PurePosixPath(name).parts)
    cursor = root
    for part in PurePosixPath(name).parts:
        cursor = cursor / part
        if cursor.is_symlink():
            raise ValueError('Symlink source is not supported: ' + name)
    if not result.resolve().is_relative_to(root.resolve()):
        raise ValueError('Source escapes selected root: ' + name)
    if not result.is_file():
        raise ValueError('Missing source file: ' + name)
    return result


def digest(stream) -> str:
    value = hashlib.sha256()
    for block in iter(lambda: stream.read(1024 * 1024), b''):
        value.update(block)
    return value.hexdigest()


def file_digest(path: Path) -> str:
    with path.open('rb') as stream:
        return digest(stream)


def inspect_archive(root: Path, archive: Path, *, exact: bool, max_bytes: int) -> dict:
    if not root.is_dir():
        raise ValueError('Source root is not a directory: ' + str(root))
    root = root.resolve()
    with zipfile.ZipFile(archive) as packed:
        names: set[str] = set()
        total = 0
        for info in packed.infolist():
            if info.is_dir():
                normal_name(info.filename.rstrip('/'))
                continue
            name = normal_name(info.filename)
            if name in names:
                raise ValueError('Duplicate archive entry: ' + name)
            if stat.S_ISLNK(info.external_attr >> 16):
                raise ValueError('Archive symlink is not supported: ' + name)
            names.add(name)
            total += info.file_size
            if total > max_bytes:
                raise ValueError('Archive exceeds selected uncompressed byte limit')
        if not names:
            raise ValueError('Archive contains no regular files')
        if exact:
            disk_names: set[str] = set()
            for candidate in root.rglob('*'):
                if candidate.is_symlink():
                    raise ValueError('Symlink in export tree: ' + str(candidate.relative_to(root)))
                if candidate.is_file():
                    disk_names.add(candidate.relative_to(root).as_posix())
            missing = sorted(disk_names - names)
            extra = sorted(names - disk_names)
            if missing or extra:
                return {'status': 'failed', 'archive': str(archive), 'diskOnly': missing,
                        'zipOnly': extra, 'scope': 'Exact web file-set parity'}
        corrupt = packed.testzip()
        if corrupt is not None:
            raise ValueError('ZIP CRC failure: ' + corrupt)
        mismatches = []
        for name in sorted(names):
            original = source_file(root, name)
            with packed.open(name) as stream:
                archived_hash = digest(stream)
            if archived_hash != file_digest(original):
                mismatches.append(name)
        return {'status': 'failed' if mismatches else 'passed', 'archive': str(archive),
                'sourceRoot': str(root), 'entries': len(names), 'uncompressedBytes': total,
                'crc': 'passed', 'mismatches': mismatches, 'exactFileSet': exact,
                'sha256': file_digest(archive)}


def load_expected(path: Path) -> dict[str, str]:
    value = json.loads(path.read_text(encoding='utf-8-sig'))
    if isinstance(value, dict):
        for key in ['after', 'artifactsAfter']:
            if key in value:
                value = value[key]
                break
    if not isinstance(value, dict) or not value:
        raise ValueError('Expected hashes must be a nonempty relative-path to SHA256 object')
    for name, sha in value.items():
        normal_name(name)
        if not isinstance(sha, str) or not re.fullmatch(r'[0-9a-fA-F]{64}', sha):
            raise ValueError('Invalid SHA256 for ' + name)
    return value


def verify(export_root: Path, web_zip: Path, *, expected_hashes: Path | None = None,
           native_root: Path | None = None, native_zip: Path | None = None,
           max_bytes: int = 1024 * 1024 * 1024) -> dict:
    report = {'scope': 'Read-only file identity checks; no gameplay, live MCP, FPS or visual claim',
              'checks': [], 'errors': []}
    try:
        report['checks'].append(inspect_archive(export_root, web_zip, exact=True, max_bytes=max_bytes))
        if (native_root is None) != (native_zip is None):
            raise ValueError('Supply both --native-root and --native-zip')
        if native_root is not None:
            report['checks'].append(inspect_archive(native_root, native_zip, exact=False, max_bytes=max_bytes))
        if expected_hashes is not None:
            expected = load_expected(expected_hashes)
            mismatches = []
            for name, sha in expected.items():
                if file_digest(source_file(export_root, name)) != sha.lower():
                    mismatches.append(name)
            report['checks'].append({'scope': 'Expected frozen export hashes',
                                     'status': 'failed' if mismatches else 'passed',
                                     'files': len(expected), 'mismatches': mismatches})
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as error:
        report['errors'].append(str(error))
    report['status'] = 'passed' if not report['errors'] and all(
        check['status'] == 'passed' for check in report['checks']) else 'failed'
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('export_root', type=Path)
    parser.add_argument('web_zip', type=Path)
    parser.add_argument('--expected-hashes', type=Path)
    parser.add_argument('--native-root', type=Path)
    parser.add_argument('--native-zip', type=Path)
    parser.add_argument('--max-bytes', type=int, default=1024 * 1024 * 1024,
                        help='Maximum uncompressed bytes in each ZIP (default 1 GiB)')
    args = parser.parse_args()
    if args.max_bytes <= 0:
        parser.error('--max-bytes must be positive')
    report = verify(args.export_root, args.web_zip, expected_hashes=args.expected_hashes,
                    native_root=args.native_root, native_zip=args.native_zip, max_bytes=args.max_bytes)
    print(json.dumps(report, indent=2, ensure_ascii=True))
    return 0 if report['status'] == 'passed' else 1


if __name__ == '__main__':
    raise SystemExit(main())
