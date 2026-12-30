#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""generate_clash.py 的最小回归测试：空机场、场景组回退、正常配置。"""

import unittest

import yaml

import generate_clash as g


def groups_by_name(data):
    return {grp["name"]: grp for grp in data["proxy-groups"]}


class GenerateClashTest(unittest.TestCase):
    def test_empty_airports_no_illegal_use_direct(self):
        data = yaml.safe_load(g.render({"airports": []}))
        self.assertNotIn("proxy-providers", data)
        for grp in data["proxy-groups"]:
            self.assertNotIn("DIRECT", grp.get("use", []))
            self.assertTrue(grp.get("proxies") or grp.get("use"))
        self.assertNotIn(g.AUTO_GROUP, groups_by_name(data))

    def test_scene_groups_fallback(self):
        cfg = {"airports": [{"name": "a", "url": "https://example.com/sub.yaml"}]}
        data = yaml.safe_load(g.render(cfg))
        groups = groups_by_name(data)
        self.assertEqual(groups[g.AI_GROUP]["proxies"], [g.AUTO_GROUP])
        self.assertEqual(groups[g.AUTO_GROUP]["interval"], 3600)
        self.assertEqual(groups[g.AUTO_GROUP]["tolerance"], 100)

    def test_normal_config(self):
        cfg = {
            "airports": [
                {
                    "name": 'a "quoted": name',
                    "url": "https://example.com/sub.yaml?token=a#b",
                    "filter": '美国|(?i)hong ?kong|"quoted"',
                }
            ],
        }
        data = yaml.safe_load(g.render(cfg))
        self.assertNotIn("proxies", data)
        self.assertEqual(data["dns"]["listen"], "127.0.0.1:1053")
        self.assertNotIn("port", data)
        self.assertIn("mixed-port", data)
        self.assertEqual(data["secret"], g.SECRET_PLACEHOLDER)


if __name__ == "__main__":
    unittest.main()
