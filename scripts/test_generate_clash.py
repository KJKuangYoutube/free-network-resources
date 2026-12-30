#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""generate_clash.py 的最小回归测试：空机场、无落地节点、正常配置。"""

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

    def test_no_landing_node_scene_groups_fallback(self):
        cfg = {"airports": [{"name": "a", "url": "https://example.com/sub.yaml"}]}
        data = yaml.safe_load(g.render(cfg))
        groups = groups_by_name(data)
        self.assertEqual(groups[g.AI_GROUP]["proxies"], [g.AUTO_GROUP])
        # 未开链式时不生成前置中转组
        self.assertNotIn(g.FRONT_GROUP, groups)
        self.assertEqual(groups[g.AUTO_GROUP]["interval"], 3600)
        self.assertEqual(groups[g.AUTO_GROUP]["tolerance"], 100)

    def test_normal_config_with_warp_and_chain(self):
        cfg = {
            "airports": [
                {
                    "name": 'a "quoted": name',
                    "url": "https://example.com/sub.yaml?token=a#b",
                    "filter": '美国|(?i)hong ?kong|"quoted"',
                }
            ],
            "standalone_nodes": {
                "cloudflare_warp": {
                    "enable": True,
                    "private_key": "YOUR_WARP_PRIVATE_KEY",
                    "public_key": "pub",
                    "ipv6": "YOUR_WARP_IPV6",
                }
            },
            "chain_proxy": {"enable": True},
        }
        data = yaml.safe_load(g.render(cfg))
        warp = data["proxies"][0]
        self.assertEqual(warp["name"], "🛡️ Cloudflare-WARP (落地出口)")
        self.assertNotIn("ipv6", warp)  # 占位 IPv6 被省略
        self.assertEqual(warp["dialer-proxy"], g.FRONT_GROUP)
        # 前置中转手动选择：不含自动优选
        self.assertNotIn("proxies", groups_by_name(data)[g.FRONT_GROUP])
        self.assertEqual(data["dns"]["listen"], "127.0.0.1:1053")
        self.assertNotIn("port", data)
        self.assertIn("mixed-port", data)
        self.assertEqual(data["secret"], g.SECRET_PLACEHOLDER)


if __name__ == "__main__":
    unittest.main()
