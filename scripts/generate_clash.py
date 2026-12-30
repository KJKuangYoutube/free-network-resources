#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
KJKuang科技狂 - Clash/Mihomo 多订阅与 WireGuard 聚合生成脚本

功能：
1. 用 PyYAML 读取 config.yaml（不存在时明确警告并改用 config.example.yaml 模板）
2. 将多个机场订阅解析为 proxy-providers
3. 注入 Cloudflare WARP 与 Proton VPN WireGuard 节点（默认关闭，见 config.example.yaml）
4. 根据配置开启/关闭 dialer-proxy 链式中继（前置中转手动选择，不自动跳）
5. 组装 Loyalsoldier 分流规则集，校验后原子写入 dist/clash.yaml

依赖：PyYAML（pip install pyyaml，或 pip install -r requirements.txt）
注意：生成物含有订阅 URL 与你启用的 WireGuard 私钥，私人版不要公开分享。
"""

import os
import sys
import tempfile
from typing import Any

try:
    import yaml
except ImportError:
    print(
        "错误：缺少依赖 PyYAML。请先运行：pip install pyyaml"
        "（或 pip install -r requirements.txt）",
        file=sys.stderr,
    )
    raise SystemExit(2)

PLACEHOLDER_PREFIX = "YOUR_"
SECRET_PLACEHOLDER = "CHANGE_ME_RANDOM_SECRET"
AUTO_GROUP = "⚡ 自动优选 (全部订阅自动测速)"
FRONT_GROUP = "🛫 前置中转选择"
MAIN_GROUP = "🚀 节点选择"
AI_GROUP = "🤖 AI专属 (ChatGPT/Claude/Gemini)"
MEDIA_GROUP = "📺 国际流媒体"
FALLBACK_GROUP = "🐟 漏网之鱼"

HEADER = """# ==============================================================================
# KJKuang科技狂 - 多订阅聚合与分流配置 (All-in-One Clash/Mihomo Profile)
# 由 scripts/generate_clash.py 生成，请改 config.yaml 后重新生成，不要手改本文件。
# ⚠️ 本文件含订阅 URL；若启用了 WARP/Proton，还含你的 WireGuard 私钥，勿公开分享。
# ⚠️ external-controller 的 secret 是占位符，导入前务必改成自己的随机字符串，
#    或删掉 external-controller/secret 两行关闭控制接口。
# 说明：广告拦截 reject 规则集（约 6.4MB）默认不启用；需要时自行添加
#   rule-providers.reject（Loyalsoldier clash-rules release/reject.txt）
#   并在 rules 最前面加 RULE-SET,reject,REJECT。
# ==============================================================================
"""


def is_placeholder(value: Any) -> bool:
    return isinstance(value, str) and value.startswith(PLACEHOLDER_PREFIX)


def load_config(path: str) -> dict[str, Any]:
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise ValueError(f"配置文件顶层必须是映射（键值对）：{path}")
    return data


def parse_airports(raw: Any) -> list[dict[str, str]]:
    if raw is None:
        return []
    if not isinstance(raw, list):
        raise ValueError("airports 必须是列表")
    airports: list[dict[str, str]] = []
    for i, item in enumerate(raw, 1):
        if not isinstance(item, dict) or not item.get("url"):
            raise ValueError(f"airports 第 {i} 项缺少 url")
        airport = {
            "name": str(item.get("name") or f"sub-{i}"),
            "url": str(item["url"]),
        }
        if item.get("filter"):
            airport["filter"] = str(item["filter"])
        airports.append(airport)
    return airports


def landing_nodes(
    standalone: dict[str, Any], chain_enable: bool, has_providers: bool
) -> tuple[list[dict[str, Any]], list[str], bool]:
    """返回 (proxies, 落地节点名列表, 是否有真实 IPv6)。"""
    proxies: list[dict[str, Any]] = []
    names: list[str] = []
    has_ipv6 = False
    defaults = {
        "cloudflare_warp": {
            "name": "Cloudflare-WARP",
            "server": "engage.cloudflareclient.com",
            "port": 2408,
            "ip": "172.16.0.2",
            "mtu": 1280,
        },
        "proton_wireguard": {
            "name": "Proton-VPN-NL",
            "server": "nl-free-01.protonvpn.net",
            "port": 51820,
            "ip": "10.2.0.2",
            "mtu": 1420,
        },
    }
    for key, fallback in defaults.items():
        node = standalone.get(key) or {}
        if not isinstance(node, dict) or not node.get("enable"):
            continue
        name = f"🛡️ {node.get('name') or fallback['name']} (落地出口)"
        private_key = str(node.get("private_key") or "")
        if not private_key or is_placeholder(private_key):
            print(
                f"警告：{key} 已启用但 private_key 仍是占位符，"
                "生成物导入后该节点无法连接，请填入你自己的私钥。",
                file=sys.stderr,
            )
            private_key = private_key or "YOUR_PRIVATE_KEY"
        proxy: dict[str, Any] = {
            "name": name,
            "type": "wireguard",
            "server": str(node.get("server") or fallback["server"]),
            "port": int(node.get("port") or fallback["port"]),
            "ip": str(node.get("ip") or fallback["ip"]),
        }
        ipv6 = node.get("ipv6")
        if ipv6 and not is_placeholder(ipv6):
            proxy["ipv6"] = str(ipv6)
            has_ipv6 = True
        proxy.update(
            {
                "private-key": private_key,
                "public-key": str(node.get("public_key") or ""),
                "udp": True,
                "mtu": int(node.get("mtu") or fallback["mtu"]),
                "remote-dns-resolve": True,
                "dns": ["1.1.1.1", "1.0.0.1"],
            }
        )
        if chain_enable and has_providers:
            proxy["dialer-proxy"] = FRONT_GROUP
        proxies.append(proxy)
        names.append(name)
    return proxies, names, has_ipv6


def rule_providers() -> dict[str, Any]:
    base = "https://raw.githubusercontent.com/Loyalsoldier/clash-rules/release"
    # 精简版：去掉与 proxy 重叠的 gfw/tld-not-cn、与 cncidr/lancidr 重叠的 GEOIP 规则，
    # reject 大集默认不启用（见文件头说明）。
    specs = {
        "icloud": "domain",
        "apple": "domain",
        "google": "domain",
        "proxy": "domain",
        "direct": "domain",
        "private": "domain",
        "telegramcidr": "ipcidr",
        "cncidr": "ipcidr",
        "lancidr": "ipcidr",
        "applications": "classical",
    }
    return {
        name: {
            "type": "http",
            "behavior": behavior,
            "url": f"{base}/{name}.txt",
            "path": f"./ruleset/{name}.yaml",
            "interval": 86400,
        }
        for name, behavior in specs.items()
    }


def build_config(config: dict[str, Any]) -> dict[str, Any]:
    airports = parse_airports(config.get("airports"))
    standalone = config.get("standalone_nodes") or {}
    if not isinstance(standalone, dict):
        raise ValueError("standalone_nodes 必须是映射")
    chain = config.get("chain_proxy") or {}
    chain_enable = bool(chain.get("enable")) if isinstance(chain, dict) else False
    settings = config.get("settings") or {}
    if not isinstance(settings, dict):
        raise ValueError("settings 必须是映射")

    provider_names = [f"sub-{i}" for i in range(1, len(airports) + 1)]
    has_providers = bool(provider_names)
    if chain_enable and not has_providers:
        print(
            "警告：chain_proxy 已开启但没有机场订阅，前置中转组不生成，"
            "落地节点将直连。",
            file=sys.stderr,
        )

    proxies, landing_names, has_ipv6 = landing_nodes(
        standalone, chain_enable, has_providers
    )

    providers: dict[str, Any] = {}
    for pid, airport in zip(provider_names, airports):
        provider: dict[str, Any] = {
            "type": "http",
            "url": airport["url"],
            "interval": 21600,
            "path": f"./proxy_providers/{pid}.yaml",
        }
        if airport.get("filter"):
            provider["filter"] = airport["filter"]
        provider["health-check"] = {
            "enable": True,
            "lazy": True,
            "interval": 3600,
            "url": "http://www.gstatic.com/generate_204",
        }
        providers[pid] = provider

    # 策略组：无机场时不生成 url-test/前置组，绝不生成 use: [DIRECT] 这类非法组；
    # 无落地节点时 AI/流媒体回退到自动优选或 DIRECT，组内不留空项。
    auto_or_direct = [AUTO_GROUP] if has_providers else ["DIRECT"]
    main_proxies = landing_names + auto_or_direct
    if not has_providers and landing_names:
        main_proxies = landing_names + ["DIRECT"]
    scene_proxies = landing_names + auto_or_direct

    groups: list[dict[str, Any]] = []
    main_group: dict[str, Any] = {
        "name": MAIN_GROUP,
        "type": "select",
        "proxies": main_proxies,
    }
    if has_providers:
        main_group["use"] = provider_names
    groups.append(main_group)

    if has_providers and chain_enable:
        # 前置中转只手动选，不含自动优选，避免链式出口随测速抖动
        groups.append(
            {"name": FRONT_GROUP, "type": "select", "use": provider_names}
        )
    if has_providers:
        groups.append(
            {
                "name": AUTO_GROUP,
                "type": "url-test",
                "url": "http://www.gstatic.com/generate_204",
                "interval": 3600,
                "lazy": True,
                "tolerance": 100,
                "use": provider_names,
            }
        )

    # AI/流媒体不嵌套「节点选择」，避免递归选回落地节点自环
    groups.append({"name": AI_GROUP, "type": "select", "proxies": scene_proxies})
    groups.append(
        {"name": MEDIA_GROUP, "type": "select", "proxies": list(reversed(scene_proxies))}
    )
    groups.append(
        {"name": FALLBACK_GROUP, "type": "select", "proxies": [MAIN_GROUP, "DIRECT"]}
    )

    result: dict[str, Any] = {
        "mixed-port": int(settings.get("mixed_port") or 7890),
        "allow-lan": False,
        "mode": "rule",
        "log-level": "info",
        "ipv6": has_ipv6,
    }
    controller = settings.get("external_controller", "127.0.0.1:9090")
    if controller:
        result["external-controller"] = str(controller)
        result["secret"] = str(settings.get("secret") or SECRET_PLACEHOLDER)

    result["dns"] = {
        "enable": True,
        "listen": "127.0.0.1:1053",
        "ipv6": has_ipv6,
        "enhanced-mode": "fake-ip",
        "fake-ip-range": "198.18.0.1/16",
        "fake-ip-filter": [
            "*.lan",
            "*.local",
            "*.localhost",
            "stun.*",
            "time.*",
            "ntp.*",
            "+.msftconnecttest.com",
            "+.msftncsi.com",
            "+.apple.com",
            "+.icloud.com",
            "+.weixin.qq.com",
            "+.servicewechat.com",
            "+.nintendo.net",
            "+.playstation.net",
            "+.xboxlive.com",
        ],
        "nameserver": ["223.5.5.5", "119.29.29.29"],
        "fallback": [
            "https://1.1.1.1/dns-query",
            "https://dns.google/dns-query",
            "tls://8.8.8.8",
        ],
        "fallback-filter": {
            "geoip": True,
            "geoip-code": "CN",
            "ipcidr": ["240.0.0.0/4"],
        },
    }
    result["proxies"] = proxies
    if providers:
        result["proxy-providers"] = providers
    result["proxy-groups"] = groups
    result["rule-providers"] = rule_providers()
    result["rules"] = [
        "RULE-SET,applications,DIRECT",
        "RULE-SET,private,DIRECT",
        # AI 平台
        f"DOMAIN-SUFFIX,openai.com,{AI_GROUP}",
        f"DOMAIN-SUFFIX,chatgpt.com,{AI_GROUP}",
        f"DOMAIN-SUFFIX,oaistatic.com,{AI_GROUP}",
        f"DOMAIN-SUFFIX,oaiusercontent.com,{AI_GROUP}",
        f"DOMAIN-SUFFIX,anthropic.com,{AI_GROUP}",
        f"DOMAIN-SUFFIX,claude.ai,{AI_GROUP}",
        f"DOMAIN-SUFFIX,claudeusercontent.com,{AI_GROUP}",
        f"DOMAIN-SUFFIX,gemini.google.com,{AI_GROUP}",
        f"DOMAIN-SUFFIX,aistudio.google.com,{AI_GROUP}",
        f"DOMAIN-SUFFIX,generativelanguage.googleapis.com,{AI_GROUP}",
        f"DOMAIN-SUFFIX,perplexity.ai,{AI_GROUP}",
        f"DOMAIN-SUFFIX,x.ai,{AI_GROUP}",
        f"DOMAIN-SUFFIX,grok.com,{AI_GROUP}",
        # DeepSeek 是国内服务，直连，不走 AI 组
        "DOMAIN-SUFFIX,deepseek.com,DIRECT",
        "DOMAIN-SUFFIX,douyin.com,DIRECT",
        "DOMAIN-SUFFIX,iesdouyin.com,DIRECT",
        # 国际流媒体
        f"DOMAIN-SUFFIX,youtube.com,{MEDIA_GROUP}",
        f"DOMAIN-SUFFIX,googlevideo.com,{MEDIA_GROUP}",
        f"DOMAIN-SUFFIX,netflix.com,{MEDIA_GROUP}",
        f"DOMAIN-SUFFIX,netflix.net,{MEDIA_GROUP}",
        f"DOMAIN-SUFFIX,nflximg.net,{MEDIA_GROUP}",
        f"DOMAIN-SUFFIX,spotify.com,{MEDIA_GROUP}",
        # 苹果服务直连（外区 Apple 服务/Apple Intelligence 可能受影响，介意可改走节点选择）
        "RULE-SET,icloud,DIRECT",
        "RULE-SET,apple,DIRECT",
        # 海外服务走代理
        f"RULE-SET,google,{MAIN_GROUP}",
        f"RULE-SET,proxy,{MAIN_GROUP}",
        f"DOMAIN-SUFFIX,telegram.org,{MAIN_GROUP}",
        f"RULE-SET,telegramcidr,{MAIN_GROUP},no-resolve",
        # 大陆直连与局域网
        "RULE-SET,direct,DIRECT",
        "RULE-SET,lancidr,DIRECT",
        "RULE-SET,cncidr,DIRECT",
        f"MATCH,{FALLBACK_GROUP}",
    ]
    return result


def render(config: dict[str, Any]) -> str:
    body = yaml.safe_dump(
        build_config(config),
        allow_unicode=True,
        sort_keys=False,
        default_flow_style=False,
    )
    return HEADER + "\n" + body


def atomic_write(path: str, content: str) -> None:
    """先写临时文件并校验 YAML 可解析，再原子替换，避免坏配置覆盖好配置。"""
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=directory, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(content)
        with open(tmp_path, encoding="utf-8") as f:
            parsed = yaml.safe_load(f)
        if not isinstance(parsed, dict) or "proxy-groups" not in parsed:
            raise ValueError("生成结果校验失败：不是合法的 Mihomo 配置结构")
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise


def main(argv: list[str] | None = None) -> int:
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_file = os.path.join(root_dir, "config.yaml")
    example_file = os.path.join(root_dir, "config.example.yaml")
    output_file = os.path.join(root_dir, "dist", "clash.yaml")

    if os.path.exists(config_file):
        target_config = config_file
    else:
        target_config = example_file
        print(
            "警告：未找到 config.yaml，改用 config.example.yaml 模板生成。\n"
            "      生成的 dist/clash.yaml 只是模板（公开小源、无私人订阅、"
            "WARP/Proton/链式默认关），不是你的个人配置。\n"
            "      要用自己的订阅，请复制 config.example.yaml 为 config.yaml 后填写，"
            "且不要把 config.yaml 提交到公开仓库。",
            file=sys.stderr,
        )

    try:
        config = load_config(target_config)
        content = render(config)
        atomic_write(output_file, content)
    except FileNotFoundError as e:
        print(f"错误：找不到配置文件：{e.filename}", file=sys.stderr)
        return 1
    except yaml.YAMLError as e:
        print(f"错误：配置文件 YAML 解析失败：{e}", file=sys.stderr)
        return 1
    except (ValueError, OSError) as e:
        print(f"错误：生成失败：{e}", file=sys.stderr)
        return 1

    airports = parse_airports(config.get("airports"))
    print(f"读取配置文件: {target_config}")
    print(f"机场订阅数量: {len(airports)}")
    print(f"成功生成 Clash 配置文件: {output_file}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
