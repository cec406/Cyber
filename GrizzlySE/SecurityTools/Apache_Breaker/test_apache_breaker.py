"""Offline subprocess and input-safety tests. No network tools are executed."""
import importlib.util
import os
from pathlib import Path
import subprocess
import sys
import unittest
from unittest.mock import patch


HERE = Path(__file__).resolve().parent


def load_script(name):
    spec = importlib.util.spec_from_file_location(name, HERE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SCRIPTS = [load_script("apache_breaker"), load_script("apache_breaker_single_IP")]


class ApacheBreakerSafetyTests(unittest.TestCase):
    def setUp(self):
        for module in SCRIPTS:
            patcher = patch.object(module, "print_status")
            patcher.start()
            self.addCleanup(patcher.stop)

    def test_ipv4_validation_and_cidr_support(self):
        for module in SCRIPTS:
            with self.subTest(script=module.__name__):
                self.assertEqual(module.validate_target("192.0.2.5"), "192.0.2.5")
                for value in ("192.0.2.5;echo injected", "--help", "192.0.2.999", "example.org", "::1"):
                    with self.assertRaises(ValueError):
                        module.validate_target(value)
        self.assertEqual(SCRIPTS[0].validate_target("192.0.2.0/24"), "192.0.2.0/24")
        for value in ("192.0.2.0/33", "192.0.2.0/255.255.255.0", "192.0.2.0/24;echo injected"):
            with self.assertRaises(ValueError):
                SCRIPTS[0].validate_target(value)
        with self.assertRaises(ValueError):
            SCRIPTS[1].validate_target("192.0.2.0/24")

    def test_invalid_targets_never_start_nmap(self):
        for module in SCRIPTS:
            with self.subTest(script=module.__name__), patch.object(module.subprocess, "run") as run:
                self.assertEqual(module.run_nmap_scan("192.0.2.1;echo injected"), [])
                run.assert_not_called()

    def test_nmap_is_passed_an_argument_list_and_output_is_parsed(self):
        output = "Nmap scan report for 192.0.2.5\n8080/tcp open http Apache Tomcat\n"
        for module in SCRIPTS:
            with self.subTest(script=module.__name__), patch.object(module.subprocess, "run") as run:
                run.return_value = subprocess.CompletedProcess([], 0, stdout=output, stderr="")
                result = module.run_nmap_scan("192.0.2.5")
                expected = [("192.0.2.5", "8080")] if module is SCRIPTS[0] else ["8080"]
                self.assertEqual(result, expected)
                args, kwargs = run.call_args
                self.assertEqual(args[0], ["nmap", "-sV", "-p", "80,8080,8443", "192.0.2.5"])
                self.assertFalse(kwargs.get("shell", False))
                self.assertTrue(kwargs["check"])

    def test_wordlist_metacharacters_are_literal_arguments(self):
        # Mock existence so the path is never opened and no files or processes are created.
        path = 'word list;$(echo injected)".txt'
        for module in SCRIPTS:
            with self.subTest(script=module.__name__), patch.object(module.os.path, "isfile", return_value=True), patch.object(module.subprocess, "run") as run:
                run.return_value = subprocess.CompletedProcess([], 0, stdout="", stderr="")
                module.run_hydra("192.0.2.5", "8080", None, None, path, None)
                args, kwargs = run.call_args
                self.assertEqual(args[0][:3], ["hydra", "-C", os.path.abspath(path)])
                self.assertIn("192.0.2.5", args[0])
                self.assertFalse(kwargs.get("shell", False))
                self.assertTrue(kwargs["check"])

    def test_separate_wordlists_and_hydra_output(self):
        output = "[8443][https-get] host: 192.0.2.5   login: testuser   password: testpass\n"
        for module in SCRIPTS:
            with self.subTest(script=module.__name__), patch.object(module.os.path, "isfile", return_value=True), patch.object(module.subprocess, "run") as run:
                run.return_value = subprocess.CompletedProcess([], 0, stdout=output, stderr="")
                result = module.run_hydra("192.0.2.5", "8443", "user list.txt", "-passwords.txt", None, None)
                expected = [("192.0.2.5", "testuser", "testpass")] if module is SCRIPTS[0] else [("testuser", "testpass")]
                self.assertEqual(result, expected)
                command = run.call_args.args[0]
                self.assertEqual(command[1:5], ["-L", os.path.abspath("user list.txt"), "-P", os.path.abspath("-passwords.txt")])
                self.assertIn("https-get", command)
                self.assertFalse(run.call_args.kwargs.get("shell", False))

    def test_invalid_hydra_host_or_port_never_starts_process(self):
        for module in SCRIPTS:
            with self.subTest(script=module.__name__), patch.object(module.subprocess, "run") as run:
                self.assertIsNone(module.run_hydra("192.0.2.1;id", "8080", None, None, "list.txt", None))
                self.assertIsNone(module.run_hydra("192.0.2.1", "-s", None, None, "list.txt", None))
                self.assertIsNone(module.run_hydra("192.0.2.1", "65536", None, None, "list.txt", None))
                run.assert_not_called()

    def test_missing_binary_and_tool_failures_are_reported(self):
        for module in SCRIPTS:
            with self.subTest(script=module.__name__), patch.object(module.subprocess, "run", side_effect=FileNotFoundError("missing")):
                self.assertEqual(module.run_nmap_scan("192.0.2.5"), [])
            with self.subTest(script=module.__name__), patch.object(module.os.path, "isfile", return_value=True), patch.object(module.subprocess, "run", side_effect=subprocess.CalledProcessError(1, ["hydra"])):
                self.assertIsNone(module.run_hydra("192.0.2.5", "8080", None, None, "list.txt", None))

    def test_cli_rejects_invalid_target_without_running_tools(self):
        for module in SCRIPTS:
            with self.subTest(script=module.__name__):
                result = subprocess.run([sys.executable, module.__file__, "192.0.2.1;echo injected", "-C", "list.txt"], capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn("invalid validate_target value", result.stderr)


if __name__ == "__main__":
    unittest.main()
