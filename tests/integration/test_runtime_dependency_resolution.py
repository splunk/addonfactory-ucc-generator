# Copyright 2026 Splunk Inc.
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0
# Unless required by applicable law or agreed to in writing, software distributed
# under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
# CONDITIONS OF ANY KIND, either express or implied. See the License for the
# specific language governing permissions and limitations under the License.
import json
import platform
import subprocess
import sys
import tarfile
from pathlib import Path

import pytest

from packaging.specifiers import SpecifierSet


def _write_addon_source(tmp_path, profiles):
    package = tmp_path / "package"
    package.mkdir()
    fixtures = Path(__file__).resolve().parents[1] / "unit" / "testdata"
    (package / "app.manifest").write_bytes((fixtures / "app.manifest").read_bytes())
    config = json.loads(
        (fixtures / "valid_config_only_configuration.json").read_text(encoding="utf-8")
    )
    del config["pages"]
    config["meta"]["dependencyProfiles"] = profiles
    (tmp_path / "globalConfig.json").write_text(json.dumps(config), encoding="utf-8")
    return package, config["meta"]["name"]


def test_lock_resolves_new_dependency_with_existing_dependencies(tmp_path):
    profiles = [
        {
            "name": name,
            "python_version": python_version,
            "os": "linux",
            "platform": "manylinux2014_x86_64",
        }
        for name, python_version in (("linux39", "3.9.25"), ("linux313", "3.13.11"))
    ]
    project_root = tmp_path / "addon"
    project_root.mkdir()
    package, addon_name = _write_addon_source(project_root, profiles)
    project = project_root / "pyproject.toml"
    (project_root / "docs").mkdir()
    (project_root / "docs" / "README.md").write_text(
        "# Packaging fixture\n", encoding="utf-8"
    )
    (tmp_path / "shared-helper").mkdir()
    (tmp_path / "shared-helper" / "pyproject.toml").write_text(
        '[project]\nname = "ucc-shared-helper"\nversion = "1.0"\n', encoding="utf-8"
    )
    (project_root / "local-helper").mkdir()
    (project_root / "local-helper" / "pyproject.toml").write_text(
        '[tool.poetry]\nname = "ucc-local-helper"\nversion = "1.0"\n'
        '[tool.poetry.dependencies]\nucc-shared-helper = {path = "../../shared-helper"}\n',
        encoding="utf-8",
    )
    existing_dependencies = """[tool.poetry]
name = "ucc-packaging-fixture"
version = "1.0.0"
description = "Test packaging with a referenced README"
authors = ["Splunk <addonfactory@splunk.com>"]
readme = "docs/README.md"

[tool.poetry.group.dev.dependencies]
ucc-local-helper = { path = "local-helper" }

[tool.poetry.dependencies]
python = ">=3.9,<3.10 || >=3.13,<3.14"
requests = "2.32.5"
urllib3 = { version = ">=2,<3", python = ">=3.13" }
"""
    project.write_text(existing_dependencies, encoding="utf-8")
    ucc = [sys.executable, "-m", "splunk_add_on_ucc_framework.main"]
    lock_command = ucc + ["lock", "--source", str(package), "--update"]
    subprocess.run(lock_command, check=True)

    # Botocore and requests both require urllib3. Botocore's upper bound
    # differs by Python version, so the two profiles need separate checks.
    project.write_text(
        existing_dependencies + 'botocore = "1.34.162"\n', encoding="utf-8"
    )
    subprocess.run(lock_command, check=True)

    lock = json.loads(
        (package / "lib" / "ucc-dependencies.lock.json").read_text(encoding="utf-8")
    )
    locked_profiles = {
        profile["configuration"]["python_version"]: {
            record["name"]: record["version"] for record in profile["requirements"]
        }
        for profile in lock["profiles"]
    }
    assert set(locked_profiles) == {"3.9.25", "3.13.11"}
    botocore_urllib3 = {
        "3.9.25": ">=1.25.4,<1.27",
        "3.13.11": ">=1.25.4,!=2.2.0,<3",
    }
    assert locked_profiles["3.13.11"]["urllib3"] in SpecifierSet(">=2,<3")
    for python_version, versions in locked_profiles.items():
        assert (
            "ucc-local-helper" not in versions and "ucc-shared-helper" not in versions
        )
        assert versions["requests"] == "2.32.5"
        assert versions["botocore"] == "1.34.162"
        assert versions["urllib3"] in SpecifierSet(">=1.21.1,<3")
        assert versions["urllib3"] in SpecifierSet(botocore_urllib3[python_version])

    output = project_root / "output"
    subprocess.run(
        ucc
        + [
            "build",
            "--source",
            str(package),
            "--output",
            str(output),
            "--ta-version",
            "1.0.0",
            "--python-binary-name",
            sys.executable,
        ],
        check=True,
    )
    package_command = ucc + [
        "package",
        "--path",
        str(output / addon_name),
        "--source",
        str(package),
        "--output",
        str(tmp_path),
    ]
    tracked_inputs = [
        project,
        project_root / "poetry.lock",
        package / "lib" / "ucc-dependencies.lock.json",
    ]
    original_contents = [path.read_bytes() for path in tracked_inputs]
    subprocess.run(package_command, check=True)
    assert len(list(tmp_path.glob("*.tar.gz"))) == 1
    assert [path.read_bytes() for path in tracked_inputs] == original_contents

    # Pin a version incompatible with botocore on Python 3.9.
    project.write_text(
        project.read_text(encoding="utf-8").replace(
            'python = ">=3.13"', 'python = ">=3.9"'
        ),
        encoding="utf-8",
    )
    rejected = tmp_path / "rejected"
    rejected.mkdir()
    result = subprocess.run(
        package_command[:-1] + [str(rejected)], capture_output=True, text=True
    )
    assert result.returncode == 1
    assert "version solving failed" in result.stderr
    assert "botocore" in result.stderr
    assert "urllib3" in result.stderr
    assert not list(rejected.iterdir())


def _installed_idna(addon):
    result = subprocess.run(
        [
            sys.executable,
            "-I",
            "-B",
            "-c",
            f"import sys; sys.path.insert(0, {str(addon / 'bin')!r})\n"
            "import import_declare_test\n"
            "import idna, json\n"
            "from importlib.metadata import version\n"
            "print(json.dumps([idna.__version__, version('idna'), idna.__file__, sys.path]))",
        ],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stderr
    return json.loads(result.stdout)


@pytest.mark.parametrize(
    "change_lock", [True, False], ids=["changed-lock", "changed-layout"]
)
def test_packaged_upgrade_isolates_previous_dependencies(tmp_path, change_lock):
    machine = platform.machine().lower()
    architecture = {"amd64": "x86_64", "aarch64": "arm64"}.get(machine, machine)
    target_os, wheel_platform = {
        "linux": (
            "linux",
            f"manylinux2014_{'aarch64' if architecture == 'arm64' else architecture}",
        ),
        "darwin": ("darwin", f"macosx_11_0_{architecture}"),
        "win32": (
            "windows",
            f"win_{'amd64' if architecture == 'x86_64' else architecture}",
        ),
    }[sys.platform]
    package, addon_name = _write_addon_source(
        tmp_path,
        [
            {
                "name": "upgrade",
                "python_version": platform.python_version(),
                "os": target_os,
                "platform": wheel_platform,
            }
        ],
    )
    ucc = [sys.executable, "-m", "splunk_add_on_ucc_framework.main"]
    archives = tmp_path / "archives"
    archives.mkdir()
    installed = tmp_path / "installed" / addon_name

    def build_and_install(addon_version, idna_version):
        (tmp_path / "pyproject.toml").write_text(
            "[tool.poetry]\n"
            "package-mode = false\n\n"
            "[tool.poetry.dependencies]\n"
            'python = ">=3.9,<4"\n'
            f'idna = "{idna_version}"\n'
            'six = "1.17.0"\n',
            encoding="utf-8",
        )
        output = tmp_path / f"build-{addon_version}"
        subprocess.run(ucc + ["lock", "--source", str(package), "--update"], check=True)
        subprocess.run(
            ucc
            + [
                "build",
                "--source",
                str(package),
                "--output",
                str(output),
                "--ta-version",
                addon_version,
                "--python-binary-name",
                sys.executable,
            ],
            check=True,
        )
        subprocess.run(
            ucc
            + [
                "package",
                "--path",
                str(output / addon_name),
                "--source",
                str(package),
                "--output",
                str(archives),
            ],
            check=True,
        )
        # Extract each build into the same install directory, leaving old files in place.
        with tarfile.open(archives / f"{addon_name}-{addon_version}.tar.gz") as archive:
            archive.extractall(installed.parent, filter="data")
        manifest = json.loads(
            (installed / "lib" / "ucc-runtime-dependencies.json").read_text(
                encoding="utf-8"
            )
        )
        profile = manifest["profiles"][0]
        relative = profile.get("path") or profile["shared_paths"][0]
        bundle = installed / "lib" / Path(*Path(relative).parts[:3])
        return bundle, manifest["lock_digest"]

    old_bundle, old_digest = build_and_install("1.0.0", "3.10")
    imported, metadata, origin, _ = _installed_idna(installed)
    assert imported == metadata == "3.10"
    old_origin = Path(origin)
    assert old_origin.is_relative_to(old_bundle.resolve())

    if not change_lock:
        assert old_origin.parent.parent == old_bundle.resolve() / "_common"
        # The source module changes where idna is placed, while six keeps _common active.
        (package / "lib" / "idna.py").write_text(
            "SOURCE_HELPER = True\n", encoding="utf-8"
        )
    expected_version = "3.11" if change_lock else "3.10"
    new_bundle, new_digest = build_and_install("2.0.0", expected_version)
    assert (new_digest != old_digest) == change_lock
    assert new_bundle != old_bundle
    assert old_origin.is_file()
    assert (old_origin.parent.parent / "idna-3.10.dist-info").is_dir()
    imported, metadata, origin, search_paths = _installed_idna(installed)
    assert imported == metadata == expected_version
    new_origin = Path(origin)
    assert new_origin.is_relative_to(new_bundle.resolve())
    if not change_lock:
        assert (new_bundle / "_common" / "six.py").is_file()
        assert not new_origin.is_relative_to((new_bundle / "_common").resolve())
    assert not any(
        Path(path).is_relative_to(old_bundle.resolve()) for path in search_paths
    )
