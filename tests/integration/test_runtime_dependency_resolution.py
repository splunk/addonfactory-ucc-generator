# Copyright 2026 Splunk Inc.
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at http://www.apache.org/licenses/LICENSE-2.0
# Unless required by applicable law or agreed to in writing, software distributed
# under the License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR
# CONDITIONS OF ANY KIND, either express or implied. See the License for the
# specific language governing permissions and limitations under the License.
import json
import subprocess
import sys

from packaging.specifiers import SpecifierSet


def test_lock_resolves_new_dependency_with_existing_dependencies(tmp_path):
    package = tmp_path / "package"
    package.mkdir()
    profiles = [
        {
            "name": name,
            "python_version": python_version,
            "os": "linux",
            "platform": "manylinux2014_x86_64",
        }
        for name, python_version in (("linux39", "3.9.25"), ("linux313", "3.13.11"))
    ]
    (tmp_path / "globalConfig.json").write_text(
        json.dumps({"meta": {"dependencyProfiles": profiles}}), encoding="utf-8"
    )
    project = tmp_path / "pyproject.toml"
    existing_dependencies = """[tool.poetry]
package-mode = false

[tool.poetry.dependencies]
python = ">=3.9,<3.10 || >=3.13,<3.14"
requests = "2.32.5"
urllib3 = { version = ">=2,<3", python = ">=3.13" }
"""
    project.write_text(existing_dependencies, encoding="utf-8")
    lock_command = [
        sys.executable,
        "-m",
        "splunk_add_on_ucc_framework.main",
        "lock",
        "--source",
        str(package),
        "--update",
    ]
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
        assert versions["requests"] == "2.32.5"
        assert versions["botocore"] == "1.34.162"
        assert versions["urllib3"] in SpecifierSet(">=1.21.1,<3")
        assert versions["urllib3"] in SpecifierSet(botocore_urllib3[python_version])
