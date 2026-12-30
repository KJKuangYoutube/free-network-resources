# 全球开源网络测试节点、多协议中继配置与公共服务资源汇编 🌐

<p align="center">
  <a href="https://kjkuang.win/">
    <img src="https://img.shields.io/badge/官方网站-kjkuang.win-orange?style=for-the-badge&logo=safari" alt="Official Website" />
  </a>
  <a href="https://www.youtube.com/@KJKUANG">
    <img src="https://img.shields.io/badge/YouTube-KJKUANG科技狂-red?style=for-the-badge&logo=youtube" alt="YouTube Channel" />
  </a>
  <img src="https://img.shields.io/badge/状态-持续更新维护-brightgreen?style=for-the-badge" alt="Status" />
  <img src="https://img.shields.io/badge/License-MIT-blue?style=for-the-badge" alt="License" />
</p>

本项目由 **[KJKUANG 科技狂](https://kjkuang.win/)** 社区发起并维护，旨在收集、评测与整理公开互联网中的**免费网络测试节点、公益中继服务、官方 WireGuard 落地配置与多协议客户端调优方案**（未做统一信誉评级，表中标注核查日期，未实测的会写明）。

无论你是跨国科研协作、海外技术开发、AI 大模型调试还是网络协议排错，都能在这里快速找到可用的备用出海中继通道。

> ⚠️ **免责声明与网络安全守则**：  
> 1. 本项目收集整理的节点与公共服务信息均来源于互联网公开社群，仅供计算机网络通信、协议分流调优及学术技术研究参考；  
> 2. **时效性说明**：公共免费节点具备多用户并发使用属性，随时可能发生网络拥堵、限速或节点下线，建议作为应急排错与备用通道；  
> 3. **敏感业务安全红线**：**严禁使用任何第三方公共免费节点登录网络银行、进行加密货币大额交易或传输核心商业敏感机密！** 建议搭配端到端加密与两跳链式代理使用。

> 🔴 **旧 WARP 私钥已暴露，必须轮换**：本仓库旧版本曾公开过一枚 WARP WireGuard 私钥，模板现已改为占位符 `YOUR_WARP_PRIVATE_KEY`。旧身份必须作废、重新注册轮换——只删文件不够，Git 历史里仍可查到旧值。不要恢复或使用旧私钥；你自己的私钥也不要提交到任何公开仓库。

---

## 目录 (Table of Contents)

- [一、 公益与免费网络测试服务商精选](#一-公益与免费网络测试服务商精选)
- [一·五、 公开订阅聚合与二维码（扫码即用）](#一五-公开订阅聚合与二维码扫码即用)
- [二、 国际大厂官方原生 WireGuard 节点提取](#二-国际大厂官方原生-wireguard-节点提取)
- [三、 核心配置中心：在线多源生成器、小火箭通用规则与云端聚合流水线](#三-核心配置中心在线多源生成器小火箭通用规则与云端聚合流水线)
- [四、 主流全平台客户端推荐与调优](#四-主流全平台客户端推荐与调优)
- [五、 常见问题排查 (FAQ)](#五-常见问题排查-faq)
- [六、 社区贡献与节点失效反馈](#六-社区贡献与节点失效反馈)

---

## 一、 公益与免费网络测试服务商精选

以下精选平台长期提供免费试用额度、签到机制或公益中转节点，支持导出为标准 Clash / Sing-box / 通用链接：

| 平台名称 | 官网地址 | 协议支持 | 服务特性与使用建议 | 核查日期 |
| :--- | :--- | :--- | :--- | :--- |
| **GLaDOS** | [glados.vip ↗](https://www.glados.vip/) | VLESS / Clash / WireGuard | 运营多年的学术友好型技术站点，提供长期免费签到计划，对高校教育网、学术检索及开发者协同支持良好。 | 未逐项核实 |
| **101Ghost** | [101ghost.com ↗](https://101ghost.com/) | Shadowsocks / Trojan | 界面现代清爽，提供常规节点与新人试用配额，支持一键导入主流客户端（额度/协议未实测）。 | 未实测 |
| **FreeV2** | [b.freev2.net ↗](https://b.freev2.net) | V2Ray / VLESS | 免费公共多节点聚合展示，适合在应急断网时快速提取单节点进行连通性测试（额度/协议未实测）。 | 未实测 |
| **End-GFW** | [end-gfw.com ↗](https://end-gfw.com) | 多协议开源隧道 | 开源社区反网络封锁项目，收集整理公开开源中继资源，适合极客研究底层通信机制。 | 未逐项核实 |
| **FreeSocks** | [freesocks.org ↗](https://freesocks.org) | Shadowsocks / 通用节点 | 提供免费网络测试节点与代理资源，适合作为备用通道与日常连通性测试（额度/协议未实测）。 | 未实测 |
| **MauerFall** | [mauerfall.uk ↗](https://mauerfall.uk/) | VLESS | 免费服务商（需注册）：FREE 套餐 ¥0/月、100GB、100Mbps、3 台设备，公益节点；注册领取免费套餐后在个人中心获取订阅链接导入，套餐到期后重新订阅 ¥0 套餐即可续用。 | 2026-12-27 |
| **URnetwork** | [ur.io ↗](https://ur.io/) | HTTPS 托管代理（SOCKS5/WireGuard 为 Pro） | P2P 共享家宽出口，免费 Community 档每天 30 GiB、不绑卡、UTC 零点刷新，免费档同时 1 个托管代理。2026-12-23 实测：**美国可用**，出口为弗吉尼亚 RCN 住宅 IP，约 6Mbps，首次连接较慢；**德国不行**，代理 CONNECT 超时无响应；**日本没测**（创建时仅 1 个 provider，池子太小）。注册后在 ur.io/app/proxies 创建 HTTPS 代理，复制 URL 导入客户端；出口是真人家庭宽带，对方关机即掉线，适合过风控与备用，不适合当主力。 | 2026-12-23 实测 |
| **Node4** | [node4.io ↗](https://node4.io/pricing) | HTTP 代理 | 免费共享代理（需注册验证邮箱）：3 个美国东海岸机房 IP、1GB/月（每月 1 日重置）、10 并发、不绑卡。2026-12-24 实测：3 个 IP 全部可用，出口即代理 IP 本身，2MB 下载约 1.2MB/s（约 10Mbps）。注册验证后在控制台 Connect 区复制用户名密码，填入客户端 HTTP 代理即可；共享机房 IP 易被站点识别，适合当免费落地/测试 IP，不适合当主力。30 天无流量会暂停，后台一键重激活换新地址。 | 2026-12-24 实测 |
| **Enzonic Proxy** | [proxy.enzonic.com ↗](https://proxy.enzonic.com/) | VLESS (Reality) / Hysteria2 / Trojan | 免费服务商（需注册）：Free 套餐 100GB/月、50Mbps、1 台设备（官网现行口径），欧洲/北美两地区（每地区 Reality/Hysteria2/Trojan 三协议）；新账号须注册满 24 小时才能领取免费套餐，领取后在个人中心获取 sing-box/Clash 订阅链接导入；连接记录保留 14 天、非无日志，敏感账号慎用。 | 2026-12-29 |
| **iKuuu** | [ikuuu.org ↗](https://ikuuu.org/) | Shadowsocks / V2Ray | 全网知名的老牌公益综合平台，支持每日签到赠送流量，节点覆盖香港、日本、美国等多个地区，稳定性较高。 | 未逐项核实 |

> 💡 **小贴士**：部分服务商官网在部分网络环境下可能打不开。换 DNS（如 `1.1.1.1`）在国内可能仍被污染、未必有效；优先找服务商的备用域名/镜像入口，或先用已有可用节点打开官网再注册。


---

## 一·五、 公开订阅聚合与二维码（扫码即用）

本仓库的聚合订阅只聚合下面 5 个公开源的**链接**（proxy-provider），不把几千个节点塞进一个文件；导入后客户端自己拉取各源节点，本仓库的规则负责分流。健康检查为 lazy 模式（组被使用时才测）、自动优选间隔 3600 秒，大包源（anaer、0xRadikal）已做地区过滤，避免频繁全量测速把手机和路由器打满。自己 Fork 生成时 `config.example.yaml` 默认只开 3 个小源，两个大包源默认注释关闭。

> ⚠️ 公开聚合源质量参差、死节点多，导入后先小范围测速再用，不要点全部测速；敏感账号不要走这些节点。
>
> 二维码与链接同步未做自动校验：扫码后请核对跳转链接与下方文字链接一致再导入。

### 聚合订阅（推荐扫这个）

```text
https://raw.githubusercontent.com/KJKuangYoutube/free-network-resources/main/dist/clash.yaml
```

<img src="./assets/qr-aggregate.svg" width="180" alt="聚合订阅二维码" />

### 各源单独订阅

| 来源 | 链接 | 二维码 |
| :--- | :--- | :--- |
| **free18** | [订阅链接](https://raw.githubusercontent.com/free18/v2ray/main/c.yaml) | <img src="./assets/qr-free18.svg" width="120" alt="free18 二维码" /> |
| **radarhub** | [订阅链接](https://radarhub.top/clash.yaml) | <img src="./assets/qr-radarhub.svg" width="120" alt="radarhub 二维码" /> |
| **anaer** | [订阅链接](https://raw.githubusercontent.com/anaer/Sub/main/clash.yaml) | <img src="./assets/qr-anaer.svg" width="120" alt="anaer 二维码" /> |
| **0xRadikal** | [订阅链接](https://raw.githubusercontent.com/0xRadikal/Free-v2ray-Configs/main/verified/clash.yaml) | <img src="./assets/qr-0xradikal.svg" width="120" alt="0xRadikal 二维码" /> |
| **vxiaov** | [订阅链接](https://raw.githubusercontent.com/vxiaov/free_proxies/main/clash/clash.provider.yaml) | <img src="./assets/qr-vxiaov.svg" width="120" alt="vxiaov 二维码" /> |

---

## 二、 国际大厂官方原生 WireGuard 节点提取

公共免费节点最大的痛点是 **“IP 机房恶名度高，频繁触发 Cloudflare 盾牌与 ChatGPT/Claude 人机风控”**。  
一种缓解办法是直接从大厂提取官方 WireGuard 节点。注意 WARP 出口是 Cloudflare 的机房 IP，不是住宅 IP，仍常被站点风控：

### 1. Cloudflare WARP 官方原生出口 (WireGuard Generator)
* **配置文件提取工具**：[lanrat.github.io/wireguard-warp-generator ↗](https://lanrat.github.io/wireguard-warp-generator/)
* **⚠️ 生成器风险**：这是第三方网页工具，你的私钥在该页面生成。优先用本地工具/官方客户端在自己设备上生成；要用网页生成器，先核对它是否开源、能否离线运行，生成后不要把私钥贴给任何人或提交到公开仓库。
* **特点**：
  * 调用 Cloudflare 官方 API 注册免费身份；
  * 生成包含公钥、私钥与分配 IPv4/IPv6 的标准 `.conf` 配置文件；
  * 出口为 Cloudflare 机房 IP，部分站点会风控或要求验证码，不保证解锁任何服务。

### 2. Proton VPN 官方免费节点 (瑞士公司，示例节点在荷兰)
* **获取入口**：[account.proton.me/u/1/vpn/WireGuard ↗](https://account.proton.me/u/1/vpn/WireGuard)
* **核心优势**：
  * Proton 公司在瑞士；本仓库示例配置的节点在荷兰（NL，`nl-free-01`），不要把节点国家写成瑞士；
  * Proton 宣称零日志（No-Logs）政策，以其官网政策与审计说明为准；
  * 后台可直接下载官方 WireGuard 配置文件，导入即用。

---

## 三、 核心配置中心：在线多源生成器、小火箭通用规则与云端聚合流水线

本项目同时提供 **在线多源聚合生成器**、**小火箭通用规则配置** 与 **GitHub Actions 云端订阅聚合器**：

---

### 🌐 1. 在线多源聚合生成器 (无需 Fork)

如果你不想注册或登录 GitHub Fork 仓库，只希望在网页中粘贴几个机场链接，直接下载现成的 `clash-config.yaml` 导入软件：
* **在线工具直达入口**：👉 **[https://kjkuang.win/tools/clash-merger ↗](https://kjkuang.win/tools/clash-merger)**
* **三大核心优势**：
  * **完全免代码**：只需在网页文本框中粘贴你的 1~5 个机场订阅地址，一键点击「生成并下载」即可获得标准 YAML 配置文件；
  * **WireGuard / WARP 自由选配**：支持纯机场多源合并；如果手里有 Cloudflare WARP 或 Proton 节点，也可按需填入并一键开启 `dialer-proxy` 链式落地；
  * **隐私说明**：该工具自称纯浏览器前端解析、不上传订阅；本仓库未对其做代码审计，粘贴私人订阅 token 前请自行核查，或改用本地脚本 `scripts/generate_clash.py` 生成。

---

### 🚀 2. 小火箭 (Shadowrocket) 通用规则配置 (`kjkuang.conf`)

很多朋友在使用小火箭时，经常遇到**“从 GitHub 下载规则一直在转圈、极度缓慢”**、**“国内微信/B站也走代理白白浪费流量”**、**“ChatGPT/Claude 经常报错打不开”** 的问题。

本项目提供一份不含节点的规则配置（官网直链经 Cloudflare CDN 分发）：
* 🚀 **官网直链 (Cloudflare CDN 分发)**：
  ```text
  https://kjkuang.win/kjkuang.conf
  ```
* 🐙 **GitHub 备用直链**：
  ```text
  https://raw.githubusercontent.com/KJKuangYoutube/free-network-resources/main/profiles/kjkuang.conf
  ```

#### 配置说明
1. **不含第三方节点**：配置中不含有任何机场节点，只负责规则分流。导入会切换小火箭当前使用的规则集；你原有导入的节点不会被删除，但分流按本配置走。
2. **动态归拢节点**：`[Proxy Group]` 里 `PROXY = select,policy-regex-filter=.*` 会把你导入的全部节点自动归拢到手动选择组，另有 `故障转移 = fallback,policy-regex-filter=.*` 组在节点失效时自动切换。
3. **文件大小**：不引用外链规则集，结合小火箭本地 `GEOIP,CN` 数据库与国内域名白名单；文件 22604 字节（约 22KB，2026-12-30 实测）。
4. **分流**：ChatGPT、Claude、Grok、Gemini 等走 PROXY 组；微信、淘宝、抖音等国内域名走直连（规则覆盖范围内，个别子域名可能仍走代理）。本配置没有广告拦截（REJECT）规则。

#### 📱 小火箭 10 秒极速导入方法：
1. 复制上方官网直链：`https://kjkuang.win/kjkuang.conf`；
2. 打开小火箭，点击底部 **「配置 (Config)」**；
3. 点击右上角 **「➕ (添加配置)」**，将链接粘贴至输入框中，点击 **「下载」**；
4. 在「远程文件」列表中找到它，**点击并选择「使用配置」**，搞定！

---

### 🚀 3. Clash / Mihomo 多订阅聚合器 (私有仓库生成)

如果你手里有多个机场订阅，又想把 Cloudflare WARP 或 Proton VPN 整合进同一个订阅里，可以在**你自己的私有仓库**里用本项目的脚本生成。

> 🔴 **私人订阅不要填进公开 Fork**：Fork 公开仓库的可见性跟随原仓库，你填进 `config.yaml` 的私人订阅 token、以及生成的 `dist/clash.yaml`（含订阅 URL，启用 WARP/Proton 时还含私钥）都会公开。要用私人订阅，先新建一个**私有仓库**，把本项目文件复制进去再填；公开 Fork 里只能放公开源。`config.yaml` 已被 `.gitignore` 忽略，但生成物 `dist/clash.yaml` 不在忽略名单内，提交前务必确认里面没有你的私人订阅。

#### 3 步走（私有仓库）：
1. **建私有仓库**：在你自己的 GitHub 账号下新建**私有**仓库，把本项目文件复制进去（只用公开源的话也可以直接 Fork）；
2. **填写你的专属配置**：
   * 复制 `config.example.yaml` 为 **`config.yaml`**（默认只开 3 个小源，大包源 anaer/0xRadikal 默认注释关闭）；
   * 在里面填入你自己的各个机场订阅链接，可选开启 Cloudflare WARP 或 Proton WireGuard（默认关闭，填好自己的密钥再开）；
3. **自动生成订阅**：
   * 仓库内置的 GitHub Actions 每天运行一次（UTC 0 点），模板有变化时生成 `dist/clash.yaml` 并提交；模板不变则不提交；
   * 私有仓库的 raw 链接需要鉴权，不能当公开订阅链接直接填进客户端；把生成的 `dist/clash.yaml` 下载到本地导入，或用你自己的私有分发方式。公开 Fork 的链接形如：
     ```text
     https://raw.githubusercontent.com/你的GitHub用户名/free-network-resources/main/dist/clash.yaml
     ```
   * 导入 **Clash Verge Rev** 或 **Mihomo Party** 后即可多机场聚合、自动测速优选与规则分流。生成前先 `pip install pyyaml`（见 `requirements.txt`）。

---

### ⚡ 4. 预制聚合模板文件 (`all-in-one-relay.yaml`)

如果你不想用脚本，只想本地测试或参考语法：
* **配置源文件**：[`profiles/all-in-one-relay.yaml`](./profiles/all-in-one-relay.yaml)
* 支持原生 `dialer-proxy` 链式代理与多订阅合并。**⚠️ 它是模板、不能直接导入**：里面的机场 URL 是占位符（`your-airport-*.com` / `YOUR_TOKEN`），WARP 私钥和 `secret` 也是占位符，必须先替换为你自己的再导入；填了私人订阅后不要公开该文件。

### 📁 文件选用决策表

| 你想做什么 | 用哪个文件 | 说明 |
| :--- | :--- | :--- |
| 直接用公开聚合订阅（Clash/Mihomo） | `dist/clash.yaml` | 含 5 个公开源；WARP 节点与 `secret` 是占位符，导入前替换或删掉 WARP 节点 |
| 用自己的机场订阅生成聚合配置 | `config.example.yaml` → `config.yaml` + `scripts/generate_clash.py` | 私人订阅只放私有仓库；默认只开小源，WARP/Proton/链式默认关 |
| 手工改一份链式中继模板 | `profiles/all-in-one-relay.yaml` | 占位机场 URL 必须替换，不能直接导入 |
| 小火箭（Shadowrocket）规则 | `profiles/kjkuang.conf` | 与 `profiles/shadowrocket.conf` 内容字节一致，任选其一；不含节点 |
| 小火箭规则（备用名） | `profiles/shadowrocket.conf` | 同上，两份保持同步 |

---

## 四、 主流全平台客户端推荐与调优

| 平台分类 | 推荐客户端 | 官方项目地址 | 核心亮点 |
| :--- | :--- | :--- | :--- |
| **桌面全能机皇 (Win/Mac/Linux)** | **Clash Verge Rev** | [clash-verge-rev ↗](https://github.com/clash-verge-rev/clash-verge-rev) | Tauri+Rust 超轻量架构，Mihomo 原生全协议驱动，支持 TUN 模式与脚本覆写。 |
| **跨平台统一体验 (iOS/Android/PC)** | **Karing** | [Karing 官方 ↗](https://github.com/KaringX/karing) | 原生支持 iOS、Android、Mac、Win，全格式订阅自动识别，图形化两跳链式代理。 |
| **移动极客首选 (iOS/iPadOS)** | **Shadowrocket (小火箭)** | [App Store ↗](https://apps.apple.com/app/shadowrocket/id932747118) | 经典国民级神器，支持首条命中规则流水线、Fallback 策略组与局域网代理共享。 |
| 安卓 / 桌面轻量 (Android/Win/Mac/Linux) | **FlClash** | [FlClash 官方 ↗](https://github.com/concord-net/FlClash) | Flutter 跨平台，0.9.6 起换 Rust 内核 Concord（读 Mihomo 配置），官方称 CPU 与内存占用更低（据其发布说明，引用前请复核）；支持订阅导入、扫码导入与 TUN，链式代理用 dialer-proxy 写法（旧 relay 组已砍）。**注意：0.9.6 起仪表盘会自动拿出口 IP 去问 iplocate、ipquery、proxycheck 等 IP 数据库打分（缓存 3 天、暂无关闭开关，备用源 ip-api.com 还是明文 http）；查分就是把「这个 IP 正有人当代理用」实时报给数据库，介意的人慎用，或只在不重要的节点上用。** |
| **新一代核心先锋 (多平台)** | **Hiddify** | [hiddify-app ↗](https://github.com/hiddify/hiddify-app) | Sing-box 原生内核驱动，高丢包网络下 Hysteria 2 / TUIC v5 抗干扰能力极强。 |

详细的各客户端配置实战教程，可参阅科技狂官方博客：
- 📖 [Clash Verge Rev 桌面端终极指南](https://kjkuang.win/posts/clash-verge-guide/)
- 📖 [Hiddify 全平台进阶指南](https://kjkuang.win/posts/hiddify-guide/)
- 📖 [Karing 全平台客户端终极指南](https://kjkuang.win/posts/karing-guide/)
- 📖 [小火箭 (Shadowrocket) 从入门到精通](https://kjkuang.win/posts/shadowrocket-guide/)
- 📖 [全平台代理客户端天梯大横评与演进史](https://kjkuang.win/posts/proxy-history/)

---

## 五、 常见问题排查 (FAQ)

#### Q1: 导入订阅后节点连通性测试全部显示超时 (Timeout)？
- **排查步骤**：
  1. 检查本地网络 DNS 是否遭遇运营商劫持。本仓库 Clash 配置的 `nameserver` 是明文 `223.5.5.5`/`119.29.29.29`，`fallback` 是 `https://1.1.1.1/dns-query` 等 DoH；排查时可尝试把本地解析改成 DoH `https://223.5.5.5/dns-query` 对比；
  2. 确认订阅链接是否已过期，可尝试手动在浏览器打开该链接确认是否有有效节点数据返回；
  3. 切换至 TCP 协议节点测试排查是否为本地网络 UDP 封锁。

#### Q2: 为什么访问网页正常，但命令行终端 `git clone` 或部分 App 无法代理？
- **解决方案**：开启客户端内的 **TUN 模式 (TUN Mode)**。传统的“系统代理”仅拦截标准浏览器 HTTP/HTTPS 流量，而 TUN 模式通过底层虚拟网络适配器接管整机所有网络栈，实现透明分流。

---

## 六、 社区贡献与节点失效反馈

欢迎全球开发者与网络极客共同维护本资源库：
- **提交新资源**：欢迎提交 [Pull Request](https://github.com/KJKuangYoutube/free-network-resources/pulls) 分享长期稳定的优质测试节点；
- **失效报告**：如发现某个平台长期无法访问或已停止运营，请随时提交 [Issue](https://github.com/KJKuangYoutube/free-network-resources/issues) 告知更新；
- **Star 支持**：如果这个项目对你的网络开发与学习有所帮助，欢迎点亮右上角的 **Star 🌟** 给予支持！

---

<p align="center">
  <b>KJKUANG 科技狂 官方技术矩阵</b><br>
  <a href="https://kjkuang.win/">官方收藏夹网站</a> · 
  <a href="https://www.youtube.com/@KJKUANG">YouTube 频道</a> · 
  <a href="https://github.com/KJKuangYoutube">GitHub 账号</a>
</p>
