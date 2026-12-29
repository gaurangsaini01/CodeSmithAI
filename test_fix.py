from pathlib import Path
import re
import unittest


class AuthRateLimitConfigTest(unittest.TestCase):
    def test_auth_endpoints_are_rate_limited_at_nginx_edge(self):
        config = Path("client/nginx.conf").read_text()

        self.assertRegex(
            config,
            r"limit_req_zone\s+\$binary_remote_addr\s+zone=auth_limit:\S+\s+rate=\d+r/[smh];",
        )
        auth_location = re.search(
            r"location\s+~\s+\^/api/\(login\|signup\)\$\s*\{(?P<body>[^}]*)\}",
            config,
        )
        self.assertIsNotNone(auth_location)
        self.assertIn("limit_req zone=auth_limit", auth_location.group("body"))
        self.assertIn("limit_req_status 429;", auth_location.group("body"))
        self.assertIn("proxy_pass http://backend:8000;", auth_location.group("body"))


if __name__ == "__main__":
    unittest.main()
