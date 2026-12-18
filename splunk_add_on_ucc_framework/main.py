#
# Copyright 2026 Splunk Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
#
import argparse
import re
import sys
from typing import Optional
from collections.abc import Sequence
import logging

from splunk_add_on_ucc_framework.commands import build
from splunk_add_on_ucc_framework.commands import init
from splunk_add_on_ucc_framework.commands import import_from_aob
from splunk_add_on_ucc_framework.commands import package
from splunk_add_on_ucc_framework.commands import validate
from splunk_add_on_ucc_framework.commands import publish
from splunk_add_on_ucc_framework import runtime_dependencies

logger = logging.getLogger("ucc_gen")


# This is a necessary change to have, so we don't release a breaking change.
# This class adds a default subparser if none specified. In our case it will be
# `build`subclass.
# This is a temporary change and everyone migrates to `ucc-gen build` instead of
# just using `ucc-gen` this will be removed.
# The limitation of this approach is that we can't have global options without a
# subparser being specified. Example is `--version`, the default subparser will
# be added here as well. But this is not a big deal for now, we don't have
# global options anyway.


class DefaultSubcommandArgumentParser(argparse.ArgumentParser):
    __default_subparser = None

    def set_default_subparser(self, name: str) -> None:
        self.__default_subparser = name

    def _parse_known_args(self, arg_strings, *args, **kwargs):  # type: ignore
        in_args = set(arg_strings)
        d_sp = self.__default_subparser
        if d_sp is not None and not {"-h", "--help"}.intersection(in_args):
            for x in self._subparsers._actions:  # type: ignore
                subparser_found = (
                    isinstance(x, argparse._SubParsersAction)
                    and len(arg_strings) > 0
                    and arg_strings[0] in x._name_parser_map.keys()
                )
                if subparser_found:
                    break
            else:
                logger.warning(
                    "Please use `ucc-gen build` if you want to build "
                    "an add-on, using just `ucc-gen` will be deprecated"
                )
                arg_strings = [d_sp] + arg_strings
        return super()._parse_known_args(arg_strings, *args, **kwargs)


def main(argv: Optional[Sequence[str]] = None) -> int:
    argv = argv if argv is not None else sys.argv[1:]
    parser = DefaultSubcommandArgumentParser(prog="ucc-gen")
    parser.set_default_subparser("build")
    subparsers = parser.add_subparsers(dest="command")

    build_parser = subparsers.add_parser("build", description="Build an add-on")
    build_parser.add_argument(
        "--source",
        type=str,
        nargs="?",
        help="folder containing the app.manifest and app source",
        default="package",
    )
    build_parser.add_argument(
        "--config",
        type=config_file_type,
        nargs="?",
        help="path to configuration file, defaults to globalConfig file in parent directory of source provided. "
        "Only .json and .yaml files are accepted.",
        default=None,
    )
    build_parser.add_argument(
        "--ta-version",
        type=str,
        help="version of add-on, default version is version specified in the "
        "package such as app.manifest, app.conf, and globalConfig file",
        default=None,
    )
    build_parser.add_argument(
        "-o",
        "--output",
        type=str,
        help="output path to store built add-on",
        default=None,
    )
    build_parser.add_argument(
        "--python-binary-name",
        type=str,
        help="Python binary name to use to install requirements",
        default="python3",
    )
    build_parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        default=False,
        help=(
            "[experimental] show detailed information about "
            "created/copied/modified/conflict files after build is complete"
        ),
    )
    build_parser.add_argument(
        "--pip-version",
        type=str,
        help="pip version that will be used to install libraries.",
        default="latest",
    )
    build_parser.add_argument(
        "--pip-legacy-resolver",
        action="store_true",
        default=False,
        help="Use old pip dependency resolver by adding flag '--use-deprecated=legacy-resolver' "
        "to pip install command.",
    )
    build_parser.add_argument(
        "--pip-custom-flag",
        help="Custom flag that will be add to pip install command",
        type=str,
        default=False,
        required=False,
    )
    build_parser.add_argument(
        "--build-custom-ui",
        help="Custom flag decides whether to try building custom UI code",
        action="store_true",
        default=False,
        required=False,
    )
    build_parser.add_argument(
        "--overwrite",
        action="store_true",
        default=False,
        help="overwrite already present output/add-on dir",
    )

    lock_parser = subparsers.add_parser(
        "lock", description="Export locked runtime dependency profiles from Poetry"
    )
    lock_parser.add_argument(
        "--source", default="package", help="add-on package source directory"
    )
    lock_parser.add_argument(
        "--config",
        type=config_file_type,
        default=None,
        help="globalConfig JSON or YAML path",
    )
    lock_parser.add_argument(
        "--poetry-binary-name",
        default="poetry",
        help="Poetry executable with the export plugin",
    )
    lock_parser.add_argument(
        "--update",
        action="store_true",
        help="explicitly run poetry lock before exporting",
    )

    package_parser = subparsers.add_parser("package", description="Package an add-on")
    package_parser.add_argument(
        "--path",
        required=True,
        type=str,
        help="path to the built add-on (should include app.manifest file)",
    )
    package_parser.add_argument(
        "-o",
        "--output",
        type=str,
        help="output path to store archived add-on",
        default=None,
    )

    package_parser.add_argument(
        "--source",
        default="package",
        help="add-on source directory for checking runtime dependency profiles",
    )
    package_parser.add_argument(
        "--config",
        type=config_file_type,
        default=None,
        help="source globalConfig JSON or YAML path for dependency profiles",
    )
    package_parser.add_argument(
        "--poetry-binary-name",
        default="poetry",
        help="Poetry executable with the export plugin for checking dependency profiles",
    )

    init_parser = subparsers.add_parser(
        "init", description="Initialize an empty add-on"
    )
    init_parser.add_argument(
        "--addon-name",
        type=str,
        help="add-on name",
        required=True,
    )
    init_parser.add_argument(
        "--addon-rest-root",
        type=str,
        help="add-on REST root",
        required=False,
        default=None,
    )
    init_parser.add_argument(
        "--addon-display-name",
        type=str,
        help="add-on display name",
        required=True,
    )
    init_parser.add_argument(
        "--addon-input-name",
        type=str,
        help="add-on input name",
        required=True,
    )
    init_parser.add_argument(
        "--addon-version",
        type=str,
        help="add-on version",
        default="0.0.1",
    )
    init_parser.add_argument(
        "--overwrite",
        action="store_true",
        default=False,
        help="overwrite already generated add-on folder",
    )
    init_parser.add_argument(
        "--need-proxy",
        action="store_true",
        required=False,
        help="Specifies if proxy is needed or not",
    )
    init_parser.add_argument(
        "--add-license",
        type=str,
        choices=[
            "Apache License 2.0",
            "MIT License",
            "SPLUNK PRE-RELEASE SOFTWARE LICENSE AGREEMENT",
        ],
        help=(
            "adds any one of license agreement such as 'Apache License 2.0', 'MIT License', or "
            "'SPLUNK PRE-RELEASE SOFTWARE LICENSE AGREEMENT' to the `<your_add-on_name>/package/LICENSES` directory."
        ),
        required=False,
        default=None,
    )
    init_parser.add_argument(
        "--include-author",
        type=str,
        help="adds author in app.mainifest under `info -> author -> name` field",
        required=False,
        default=None,
    )

    import_from_aob_parser = subparsers.add_parser(
        "import-from-aob", description="[Experimental] Import from AoB"
    )
    import_from_aob_parser.add_argument(
        "--addon-name",
        type=str,
        help="add-on name",
        required=True,
    )
    validate_parser = subparsers.add_parser(
        "validate", description="Used to validate Splunk app using Splunk appinspect"
    )
    validate_parser.add_argument(
        "--addon-path",
        type=str,
        help="Path of the Splunk app.",
        required=True,
    )
    validate_parser.add_argument(
        "--output-file",
        type=str,
        help="Write detailed AppInspect validation output to a file.",
        required=False,
        default=None,
    )
    validate_parser.add_argument(
        "--log-level",
        type=str,
        help="Set the AppInspect logging level, for example DEBUG, INFO, WARNING, ERROR, or CRITICAL.",
        required=False,
        default=None,
    )
    validate_parser.add_argument(
        "--log-file",
        type=str,
        help="Write AppInspect logs to a file.",
        required=False,
        default=None,
    )
    validate_parser.add_argument(
        "--max-messages",
        type=str,
        help="Limit the number of AppInspect messages per check, or use all.",
        required=False,
        default=None,
    )

    publish_parser = subparsers.add_parser(
        "publish", description="Publish package to the Splunkbase"
    )
    publish_parser.add_argument(
        "--app-id",
        type=int,
        help="Splunkbase numerical app id listed in the URL of the app details page.",
        required=True,
    )
    publish_parser.add_argument(
        "--package-path",
        type=str,
        help="path to the package file (.tar.gz) to be published",
        required=True,
    )
    publish_parser.add_argument(
        "--splunk-versions",
        type=str,
        help="The Splunk version(s) that the package is compatible with. For example, '9.1,9.2'.",
        required=True,
    )
    publish_parser.add_argument(
        "--cim-versions",
        type=str,
        help="The CIM version(s) that the release is compatible with. For example, '4.9,6.1'.",
        required=True,
    )
    publish_parser.add_argument(
        "--make-visible",
        dest="visibility",
        help="The release is to be visible upon package validation success.",
        action="store_true",
    )
    publish_parser.add_argument(
        "--username", type=str, help="Username of the splunkbase account", required=True
    )
    publish_parser.add_argument(
        "--password", type=str, help="Password of the splunkbase account", required=True
    )

    args = parser.parse_args(argv)
    if args.command == "lock":
        try:
            runtime_dependencies.lock_dependencies(
                args.source, args.config, args.poetry_binary_name, args.update
            )
        except (
            runtime_dependencies.DependencyProfileError,
            OSError,
            ValueError,
        ) as error:
            parser.exit(1, f"Dependency locking failed: {error}\n")
    if args.command == "build":
        build.generate(
            source=args.source,
            config_path=args.config,
            addon_version=args.ta_version,
            output_directory=args.output,
            python_binary_name=args.python_binary_name,
            verbose_file_summary_report=args.verbose,
            pip_version=args.pip_version,
            pip_legacy_resolver=args.pip_legacy_resolver,
            pip_custom_flag=args.pip_custom_flag,
            build_custom_ui=args.build_custom_ui,
            overwrite=args.overwrite,
        )
    if args.command == "package":
        package.package(
            path_to_built_addon=args.path,
            output_directory=args.output,
            source=args.source,
            config_path=args.config,
            poetry_binary_name=args.poetry_binary_name,
        )
    if args.command == "validate":
        validate.validate(
            file_path=args.addon_path,
            output_file=args.output_file,
            log_level=args.log_level,
            log_file=args.log_file,
            max_messages=args.max_messages,
        )
    if args.command == "init":
        init.init(
            addon_name=args.addon_name,
            addon_rest_root=args.addon_rest_root,
            addon_display_name=args.addon_display_name,
            addon_input_name=args.addon_input_name,
            addon_version=args.addon_version,
            overwrite=args.overwrite,
            need_proxy=args.need_proxy,
            add_license=args.add_license,
            include_author=args.include_author,
        )
    if args.command == "import-from-aob":
        import_from_aob.import_from_aob(
            addon_name=args.addon_name,
        )
    if args.command == "publish":
        publish.publish_package(
            app_id=args.app_id,
            package_path=args.package_path,
            splunk_versions=args.splunk_versions,
            cim_versions=args.cim_versions,
            visibility=args.visibility,
            username=args.username,
            password=args.password,
        )
    return 0


def config_file_type(filename: str) -> str:
    pattern = re.compile(r".*\.(json|yaml)$")
    if not pattern.match(filename):
        msg = f"Global config file should be a JSON or YAML file. Provided: {filename}"
        logger.error(msg)
        raise argparse.ArgumentTypeError(msg)
    return filename


if __name__ == "__main__":
    raise SystemExit(main())
